from app.schemas.agent import AgentExecutionContext, AgentResponse
from app.schemas.modules import ModuleCard
from app.services.modules.base import build_placeholder_response


def run_docupilot_assistant(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    return build_placeholder_response(
        module=module,
        context=context,
        assistant_message=(
            "DocuPilot Assistant is working. "
            "General document copilot orchestration is ready, but the real LLM-backed response layer is not connected yet."
        ),
        module_family="general_document_chat",
        next_backend_step="connect document summarization and conversational Q&A pipeline",
        reasoning_text="Recognized this as a general document copilot workflow.",
        execution_text="Dispatched request to DocuPilot Assistant module handler.",
        validation_text="Prepared open-ended document assistant placeholder flow for future VLM integration.",
    )