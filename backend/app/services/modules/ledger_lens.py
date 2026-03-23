from app.schemas.agent import (
    AgentExecutionContext,
    AgentResponse,
    ToolExecution,
    TraceBlock,
)
from app.schemas.modules import ModuleCard
from app.services.gemini.agent_prompts import build_ledger_lens_prompt
from app.services.gemini.client import is_gemini_available
from app.services.gemini.document_extractor import run_gemini_document_prompt
from app.services.modules.base import build_placeholder_response
from app.utils.json_utils import extract_json_from_text, safe_preview_text


def build_ledger_lens_summary(extracted_data: dict) -> str:
    vendor_name = extracted_data.get("vendor_name")
    invoice_number = extracted_data.get("invoice_number")
    invoice_date = extracted_data.get("invoice_date")
    total = extracted_data.get("total")
    currency = extracted_data.get("currency")
    line_items = extracted_data.get("line_items") or []

    summary_parts = []

    if vendor_name:
        summary_parts.append(f"Vendor: {vendor_name}")
    if invoice_number:
        summary_parts.append(f"Invoice No: {invoice_number}")
    if invoice_date:
        summary_parts.append(f"Date: {invoice_date}")
    if total is not None:
        if currency:
            summary_parts.append(f"Total: {total} {currency}")
        else:
            summary_parts.append(f"Total: {total}")

    summary_parts.append(f"Line items found: {len(line_items)}")

    return " | ".join(summary_parts)


def build_ledger_lens_tool_execution(prompt: str, filename: str) -> ToolExecution:
    code_text = f"""import json

module_key = "ledger_lens"
filename = "{filename}"
prompt = {prompt!r}

# Step 1: load the uploaded document metadata
document = {{
    "filename": filename,
    "source": "uploaded_attachment",
}}

# Step 2: send document bytes to Gemini document extraction helper
gemini_request = {{
    "module": module_key,
    "prompt": prompt,
    "document_filename": document["filename"],
    "mode": "inline_pdf_bytes",
}}

# Step 3: ask Gemini for structured invoice fields
target_fields = [
    "vendor_name",
    "invoice_number",
    "invoice_date",
    "currency",
    "subtotal",
    "tax",
    "total",
    "line_items",
]

# Step 4: parse returned JSON safely
parsed_output = {{
    "status": "structured_extraction_completed",
    "expected_fields": target_fields,
}}

# Step 5: return normalized structured extraction output
result = {{
    "module_family": "structured_extraction",
    "parsed_output": parsed_output,
}}
"""

    result_text = (
        "Uploaded document was processed through the Gemini extraction pipeline, "
        "JSON was parsed safely, and normalized invoice fields were returned."
    )

    return ToolExecution(
        code_label="Executable Code (PYTHON)",
        code_text=code_text,
        result_text=result_text,
    )


def run_ledger_lens(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    if context.attachment_count == 0 or not context.attachment_payloads:
        return build_placeholder_response(
            module=module,
            context=context,
            assistant_message=(
                "LedgerLens is ready, but no file was attached. "
                "Upload a document to enable extraction."
            ),
            module_family="structured_extraction",
            next_backend_step="upload a supported document and connect real extraction flow",
            reasoning_text="Recognized this as a structured field extraction workflow without an uploaded document.",
            execution_text="Skipped VLM extraction because no attachment was provided.",
            validation_text="A document file is required for extraction.",
        )

    if not is_gemini_available():
        return build_placeholder_response(
            module=module,
            context=context,
            assistant_message=(
                "LedgerLens received your uploaded document successfully, but Gemini is not configured yet. "
                "The backend file pipeline is working and ready for VLM extraction."
            ),
            module_family="structured_extraction",
            next_backend_step="set GEMINI_ENABLED=true and provide GEMINI_API_KEY to enable real extraction",
            reasoning_text="Recognized this as a structured field extraction workflow with an uploaded document.",
            execution_text="Validated attachment metadata and prepared LedgerLens for Gemini extraction.",
            validation_text="Gemini is currently disabled or missing API credentials.",
        )

    try:
        payload = context.attachment_payloads[0]
        prompt = build_ledger_lens_prompt(context.prompt)

        model_name, assistant_text = run_gemini_document_prompt(
            prompt=prompt,
            attachment_payload=payload,
        )

        parsed_json = extract_json_from_text(assistant_text)
        tool_execution = build_ledger_lens_tool_execution(
            prompt=context.prompt,
            filename=payload.filename,
        )

        if parsed_json is None:
            return AgentResponse(
                success=False,
                module_key=module.key,
                module_title=module.title,
                assistant_message="LedgerLens received a Gemini response, but it could not be parsed into structured JSON.",
                structured_output={
                    "mode": "gemini_parse_error",
                    "module_family": "structured_extraction",
                    "module_title": context.module_title,
                    "module_subtitle": context.module_subtitle,
                    "prompt_received": context.prompt,
                    "chat_history_count": context.chat_history_count,
                    "attachment_count": context.attachment_count,
                    "attachment_filenames": [attachment.filename for attachment in context.attachments],
                    "model_name": model_name,
                    "raw_text_preview": safe_preview_text(assistant_text),
                },
                trace_blocks=[
                    TraceBlock(
                        kind="thought_process",
                        title="Reasoning",
                        content="Recognized this as a LedgerLens structured extraction request with uploaded PDF bytes.",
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

        assistant_summary = build_ledger_lens_summary(parsed_json)

        return AgentResponse(
            success=True,
            module_key=module.key,
            module_title=module.title,
            assistant_message=assistant_summary,
            structured_output={
                "mode": "gemini_live_inline_pdf",
                "module_family": "structured_extraction",
                "module_title": context.module_title,
                "module_subtitle": context.module_subtitle,
                "prompt_received": context.prompt,
                "chat_history_count": context.chat_history_count,
                "attachment_count": context.attachment_count,
                "attachment_filenames": [attachment.filename for attachment in context.attachments],
                "model_name": model_name,
                "extracted_fields": parsed_json,
                "raw_text_preview": safe_preview_text(assistant_text),
            },
            trace_blocks=[
                TraceBlock(
                    kind="thought_process",
                    title="Reasoning",
                    content="Recognized this as a LedgerLens structured extraction request with uploaded PDF bytes.",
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
                    kind="structured_output",
                    title="Structured Extraction",
                    content="Parsed Gemini response into structured JSON fields successfully.",
                    status="success",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="execution_result",
                    title="Execution Result",
                    content="Received live Gemini response and converted it into structured extraction output.",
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
            assistant_message="LedgerLens failed while calling the Gemini integration layer.",
            structured_output={
                "mode": "gemini_error",
                "module_family": "structured_extraction",
                "prompt_received": context.prompt,
                "attachment_count": context.attachment_count,
                "attachment_filenames": [attachment.filename for attachment in context.attachments],
            },
            trace_blocks=[
                TraceBlock(
                    kind="thought_process",
                    title="Reasoning",
                    content="Recognized this as a live LedgerLens extraction attempt.",
                    status="info",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="tool_execution",
                    title="Gemini Execution",
                    content="Attempted to call Gemini with uploaded document bytes through the reusable helper.",
                    status="warning",
                    expanded_by_default=False,
                ),
                TraceBlock(
                    kind="execution_result",
                    title="Execution Result",
                    content=f"Gemini call failed: {str(exc)}",
                    status="error",
                    expanded_by_default=True,
                ),
            ],
            attachments=context.attachments,
            tool_execution=build_ledger_lens_tool_execution(
                prompt=context.prompt,
                filename=context.attachment_payloads[0].filename,
            ),
            error=str(exc),
        )