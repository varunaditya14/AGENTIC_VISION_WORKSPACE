from app.schemas.agent import (
    AgentExecutionContext,
    AgentRequest,
    AttachmentMetadata,
    AttachmentPayload,
)
from app.schemas.modules import ModuleCard


def build_execution_context(
    request: AgentRequest,
    module: ModuleCard,
    attachments: list[AttachmentMetadata] | None = None,
    attachment_payloads: list[AttachmentPayload] | None = None,
) -> AgentExecutionContext:
    normalized_attachments = attachments or []
    normalized_payloads = attachment_payloads or []

    return AgentExecutionContext(
        module_key=module.key,
        module_title=module.title,
        module_subtitle=module.subtitle,
        prompt=request.prompt.strip(),
        chat_history=request.chat_history,
        chat_history_count=len(request.chat_history),
        attachments=normalized_attachments,
        attachment_payloads=normalized_payloads,
        attachment_count=len(normalized_attachments),
    )