from app.schemas.agent import AgentExecutionContext, AgentResponse
from app.schemas.modules import ModuleCard
from app.services.modules.base import build_placeholder_response


def run_proofmark_inspector(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    return build_placeholder_response(
        module=module,
        context=context,
        assistant_message=(
            "ProofMark Inspector is active. "
            "The trust-signal inspection logic is not connected yet, but authenticity-oriented orchestration is ready."
        ),
        module_family="authenticity_review",
        next_backend_step="connect stamp, signature, and completeness inspection",
        reasoning_text="Recognized this as a trust-signal and authenticity inspection workflow.",
        execution_text="Dispatched request to ProofMark Inspector module handler.",
        validation_text="Prepared authenticity placeholder flow for future signature, stamp, and risk review.",
    )