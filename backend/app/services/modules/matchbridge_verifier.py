from app.schemas.agent import AgentExecutionContext, AgentResponse
from app.schemas.modules import ModuleCard
from app.services.modules.base import build_placeholder_response


def run_matchbridge_verifier(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    return build_placeholder_response(
        module=module,
        context=context,
        assistant_message=(
            "MatchBridge Verifier is connected. "
            "The cross-document comparison engine is not wired yet, but the reconciliation workflow is ready."
        ),
        module_family="document_comparison",
        next_backend_step="connect two-document field matching and mismatch reporting",
        reasoning_text="Recognized this as a document-to-document comparison workflow.",
        execution_text="Dispatched request to MatchBridge Verifier module handler.",
        validation_text="Prepared comparison placeholder flow for future field alignment and mismatch summary.",
    )