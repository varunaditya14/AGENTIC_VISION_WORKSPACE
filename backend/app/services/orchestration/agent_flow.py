from fastapi import HTTPException, status

from app.schemas.agent import (
    AgentRequest,
    AgentResponse,
    AttachmentMetadata,
    AttachmentPayload,
)
from app.services.modules.catalog import get_module_by_key
from app.services.orchestration.context_builder import build_execution_context
from app.services.orchestration.module_router import get_module_handler


def run_agent_flow(
    request: AgentRequest,
    attachments: list[AttachmentMetadata] | None = None,
    attachment_payloads: list[AttachmentPayload] | None = None,
) -> AgentResponse:
    module = get_module_by_key(request.module_key)
    if module is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown module key: {request.module_key}",
        )

    handler = get_module_handler(request.module_key)
    if handler is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"No handler registered for module key: {request.module_key}",
        )

    context = build_execution_context(
        request,
        module,
        attachments=attachments,
        attachment_payloads=attachment_payloads,
    )
    return handler(context, module)