import json
from typing import Annotated

from fastapi import APIRouter, File, Form, UploadFile

from app.schemas.agent import AgentRequest, AgentResponse, ChatHistoryMessage
from app.schemas.modules import ModuleCatalogResponse
from app.services.document.mime import build_attachment_payload, payload_to_metadata
from app.services.modules.catalog import get_module_catalog
from app.services.orchestration.agent_flow import run_agent_flow

router = APIRouter(prefix="/agent", tags=["agent"])


@router.get("/modules", response_model=ModuleCatalogResponse)
def list_modules() -> ModuleCatalogResponse:
    return ModuleCatalogResponse(success=True, modules=get_module_catalog())


@router.post("/respond", response_model=AgentResponse)
def respond(request: AgentRequest) -> AgentResponse:
    return run_agent_flow(request)


@router.post("/respond-with-file", response_model=AgentResponse)
async def respond_with_file(
    module_key: Annotated[str, Form(...)],
    prompt: Annotated[str, Form(...)],
    chat_history_json: Annotated[str, Form()] = "[]",
    file: Annotated[UploadFile, File(...)] = None,
) -> AgentResponse:
    parsed_chat_history_raw = json.loads(chat_history_json)
    parsed_chat_history = [ChatHistoryMessage(**item) for item in parsed_chat_history_raw]

    request = AgentRequest(
        module_key=module_key,
        prompt=prompt,
        chat_history=parsed_chat_history,
    )

    payload = await build_attachment_payload(file)
    metadata = payload_to_metadata(payload)

    return run_agent_flow(
        request,
        attachments=[metadata],
        attachment_payloads=[payload],
    )