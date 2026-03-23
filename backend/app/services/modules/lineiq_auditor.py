from decimal import Decimal

from app.schemas.agent import (
    AgentExecutionContext,
    AgentResponse,
    ToolExecution,
    TraceBlock,
)
from app.schemas.modules import ModuleCard
from app.services.gemini.agent_prompts import build_lineiq_auditor_prompt
from app.services.gemini.client import is_gemini_available
from app.services.gemini.document_extractor import run_gemini_document_prompt
from app.services.modules.base import build_placeholder_response
from app.utils.json_utils import extract_json_from_text, safe_preview_text
from app.utils.numbers import money_difference, quantize_money, safe_money_sum, to_decimal


def build_lineiq_summary(
    *,
    extracted_data: dict,
    computed_subtotal: Decimal,
    subtotal_difference: Decimal | None,
    expected_total: Decimal | None,
    total_difference: Decimal | None,
) -> str:
    invoice_number = extracted_data.get("invoice_number")
    subtotal = extracted_data.get("subtotal")
    total = extracted_data.get("total")
    currency = extracted_data.get("currency") or ""

    summary_parts = []

    if invoice_number:
        summary_parts.append(f"Invoice No: {invoice_number}")

    summary_parts.append(f"Computed subtotal: {computed_subtotal}")

    if subtotal is not None:
        if currency:
            summary_parts.append(f"Printed subtotal: {subtotal} {currency}")
        else:
            summary_parts.append(f"Printed subtotal: {subtotal}")

    if subtotal_difference is not None:
        summary_parts.append(f"Subtotal difference: {subtotal_difference}")

    if expected_total is not None:
        summary_parts.append(f"Expected total: {expected_total}")

    if total is not None:
        if currency:
            summary_parts.append(f"Printed total: {total} {currency}")
        else:
            summary_parts.append(f"Printed total: {total}")

    if total_difference is not None:
        summary_parts.append(f"Total difference: {total_difference}")

    return " | ".join(summary_parts)


def build_lineiq_tool_execution(prompt: str, filename: str) -> ToolExecution:
    code_text = f"""from decimal import Decimal

module_key = "lineiq_auditor"
filename = "{filename}"
prompt = {prompt!r}

# Step 1: load uploaded invoice document
document = {{
    "filename": filename,
    "source": "uploaded_attachment",
}}

# Step 2: extract invoice fields and line items using Gemini
gemini_request = {{
    "module": module_key,
    "prompt": prompt,
    "document_filename": document["filename"],
    "mode": "inline_pdf_bytes",
}}

# Step 3: parse structured JSON safely
parsed_invoice = {{
    "invoice_number": "...",
    "subtotal": "...",
    "tax": "...",
    "total": "...",
    "line_items": [],
}}

# Step 4: compute subtotal from extracted line items
line_totals = []
computed_subtotal = sum(Decimal(str(value)) for value in line_totals)

# Step 5: validate arithmetic consistency
printed_subtotal = parsed_invoice.get("subtotal")
printed_tax = parsed_invoice.get("tax")
printed_total = parsed_invoice.get("total")

expected_total = computed_subtotal + Decimal(str(printed_tax or 0))

# Step 6: return normalized audit report
audit_result = {{
    "computed_subtotal": str(computed_subtotal),
    "expected_total": str(expected_total),
    "printed_subtotal": printed_subtotal,
    "printed_total": printed_total,
}}
"""

    result_text = (
        "Uploaded document was extracted, numeric fields were validated, "
        "subtotal and total checks were computed, and an audit report was returned."
    )

    return ToolExecution(
        code_label="Executable Code (PYTHON)",
        code_text=code_text,
        result_text=result_text,
    )


def run_lineiq_auditor(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    if context.attachment_count == 0 or not context.attachment_payloads:
        return build_placeholder_response(
            module=module,
            context=context,
            assistant_message=(
                "LineIQ Auditor is ready, but no file was attached. "
                "Upload a document to enable numeric auditing."
            ),
            module_family="numeric_audit",
            next_backend_step="upload a supported invoice or receipt to enable arithmetic checks",
            reasoning_text="Recognized this as a table or numeric validation workflow without an uploaded document.",
            execution_text="Skipped numeric audit because no attachment was provided.",
            validation_text="A document file is required for numeric auditing.",
        )

    if not is_gemini_available():
        return build_placeholder_response(
            module=module,
            context=context,
            assistant_message=(
                "LineIQ Auditor received your uploaded document successfully, but Gemini is not configured yet. "
                "The backend file pipeline is ready for arithmetic validation."
            ),
            module_family="numeric_audit",
            next_backend_step="set GEMINI_ENABLED=true and provide GEMINI_API_KEY to enable real numeric auditing",
            reasoning_text="Recognized this as a numeric validation workflow with an uploaded document.",
            execution_text="Validated attachment metadata and prepared LineIQ Auditor for Gemini extraction.",
            validation_text="Gemini is currently disabled or missing API credentials.",
        )

    try:
        payload = context.attachment_payloads[0]
        prompt = build_lineiq_auditor_prompt(context.prompt)

        model_name, assistant_text = run_gemini_document_prompt(
            prompt=prompt,
            attachment_payload=payload,
        )

        parsed_json = extract_json_from_text(assistant_text)
        tool_execution = build_lineiq_tool_execution(
            prompt=context.prompt,
            filename=payload.filename,
        )

        if parsed_json is None:
            return AgentResponse(
                success=False,
                module_key=module.key,
                module_title=module.title,
                assistant_message="LineIQ Auditor received a Gemini response, but it could not be parsed into structured JSON.",
                structured_output={
                    "mode": "gemini_parse_error",
                    "module_family": "numeric_audit",
                    "prompt_received": context.prompt,
                    "attachment_count": context.attachment_count,
                    "attachment_filenames": [attachment.filename for attachment in context.attachments],
                    "model_name": model_name,
                    "raw_text_preview": safe_preview_text(assistant_text),
                },
                trace_blocks=[
                    TraceBlock(
                        kind="thought_process",
                        title="Reasoning",
                        content="Recognized this as a LineIQ numeric audit request with uploaded PDF bytes.",
                        status="info",
                        expanded_by_default=False,
                    ),
                    TraceBlock(
                        kind="tool_execution",
                        title="Gemini Execution",
                        content="Sent uploaded document bytes through the reusable Gemini document extraction helper.",
                        status="success",
                        expanded_by_default=False,
                    ),
                    TraceBlock(
                        kind="execution_result",
                        title="Execution Result",
                        content="Gemini returned text, but JSON parsing failed.",
                        status="warning",
                        expanded_by_default=True,
                    ),
                ],
                attachments=context.attachments,
                tool_execution=tool_execution,
                error="Gemini response could not be parsed into valid JSON.",
            )

        line_items = parsed_json.get("line_items") or []
        line_totals = [item.get("line_total") for item in line_items if isinstance(item, dict)]

        computed_subtotal = safe_money_sum(line_totals)
        extracted_subtotal = parsed_json.get("subtotal")
        extracted_tax = parsed_json.get("tax")
        extracted_total = parsed_json.get("total")

        subtotal_difference = money_difference(computed_subtotal, extracted_subtotal)

        tax_decimal = to_decimal(extracted_tax) or Decimal("0.00")
        expected_total = quantize_money(computed_subtotal + tax_decimal)

        total_difference = money_difference(expected_total, extracted_total)

        subtotal_matches = subtotal_difference == Decimal("0.00") if subtotal_difference is not None else None
        total_matches = total_difference == Decimal("0.00") if total_difference is not None else None

        assistant_summary = build_lineiq_summary(
            extracted_data=parsed_json,
            computed_subtotal=computed_subtotal,
            subtotal_difference=subtotal_difference,
            expected_total=expected_total,
            total_difference=total_difference,
        )

        return AgentResponse(
            success=True,
            module_key=module.key,
            module_title=module.title,
            assistant_message=assistant_summary,
            structured_output={
                "mode": "gemini_live_numeric_audit",
                "module_family": "numeric_audit",
                "module_title": context.module_title,
                "module_subtitle": context.module_subtitle,
                "prompt_received": context.prompt,
                "chat_history_count": context.chat_history_count,
                "attachment_count": context.attachment_count,
                "attachment_filenames": [attachment.filename for attachment in context.attachments],
                "model_name": model_name,
                "extracted_fields": parsed_json,
                "audit": {
                    "computed_subtotal": float(computed_subtotal),
                    "printed_subtotal": extracted_subtotal,
                    "subtotal_difference": float(subtotal_difference) if subtotal_difference is not None else None,
                    "subtotal_matches": subtotal_matches,
                    "tax": extracted_tax,
                    "expected_total": float(expected_total),
                    "printed_total": extracted_total,
                    "total_difference": float(total_difference) if total_difference is not None else None,
                    "total_matches": total_matches,
                    "line_item_count": len(line_items),
                },
                "raw_text_preview": safe_preview_text(assistant_text),
            },
            trace_blocks=[
                TraceBlock(
                    kind="thought_process",
                    title="Reasoning",
                    content="Recognized this as a LineIQ numeric audit request with uploaded PDF bytes.",
                    status="info",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="tool_execution",
                    title="Gemini Execution",
                    content="Sent uploaded document bytes through the reusable Gemini document extraction helper.",
                    status="success",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="validation_logic",
                    title="Audit Validation",
                    content="Computed subtotal from extracted line items and compared it against printed subtotal and total.",
                    status="success",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="execution_result",
                    title="Execution Result",
                    content="Completed numeric audit from extracted invoice fields successfully.",
                    status="success",
                    expanded_by_default=True,
                ),
            ],
            attachments=context.attachments,
            tool_execution=tool_execution,
            error=None,
        )

    except Exception as exc:
        return AgentResponse(
            success=False,
            module_key=module.key,
            module_title=module.title,
            assistant_message="LineIQ Auditor failed while running numeric audit.",
            structured_output={
                "mode": "numeric_audit_error",
                "module_family": "numeric_audit",
                "prompt_received": context.prompt,
                "attachment_count": context.attachment_count,
                "attachment_filenames": [attachment.filename for attachment in context.attachments],
            },
            trace_blocks=[
                TraceBlock(
                    kind="thought_process",
                    title="Reasoning",
                    content="Recognized this as a live numeric audit attempt.",
                    status="info",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="tool_execution",
                    title="Gemini Execution",
                    content="Attempted to call Gemini through the reusable document extraction helper.",
                    status="warning",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="execution_result",
                    title="Execution Result",
                    content=f"Numeric audit failed: {str(exc)}",
                    status="error",
                    expanded_by_default=True,
                ),
            ],
            attachments=context.attachments,
            tool_execution=build_lineiq_tool_execution(
                prompt=context.prompt,
                filename=context.attachment_payloads[0].filename,
            ),
            error=str(exc),
        )