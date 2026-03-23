from app.schemas.agent import AgentExecutionContext, AgentResponse, TraceBlock
from app.schemas.modules import ModuleCard


def build_placeholder_response(
    *,
    module: ModuleCard,
    context: AgentExecutionContext,
    assistant_message: str,
    module_family: str,
    next_backend_step: str,
    reasoning_text: str,
    execution_text: str,
    validation_text: str | None = None,
) -> AgentResponse:
    trace_blocks = [
        TraceBlock(
            kind="thought_process",
            title="Reasoning",
            content=reasoning_text,
            status="info",
            expanded_by_default=False,
        ),
        TraceBlock(
            kind="tool_execution",
            title="Module Execution",
            content=execution_text,
            status="success",
            expanded_by_default=False,
        ),
    ]

    if validation_text:
        trace_blocks.append(
            TraceBlock(
                kind="validation_logic",
                title="Validation Logic",
                content=validation_text,
                status="info",
                expanded_by_default=False,
            )
        )

    trace_blocks.append(
        TraceBlock(
            kind="execution_result",
            title="Execution Result",
            content="Returned placeholder module response through the orchestration layer.",
            status="success",
            expanded_by_default=True,
        )
    )

    return AgentResponse(
        success=True,
        module_key=module.key,
        module_title=module.title,
        assistant_message=assistant_message,
        structured_output={
            "mode": "placeholder",
            "module_family": module_family,
            "module_title": context.module_title,
            "module_subtitle": context.module_subtitle,
            "prompt_received": context.prompt,
            "chat_history_count": context.chat_history_count,
            "attachment_count": context.attachment_count,
            "attachment_filenames": [attachment.filename for attachment in context.attachments],
            "next_backend_step": next_backend_step,
        },
        trace_blocks=trace_blocks,
        attachments=context.attachments,
        error=None,
    )