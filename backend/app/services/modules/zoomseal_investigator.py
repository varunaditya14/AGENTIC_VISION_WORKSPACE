from app.schemas.agent import AgentExecutionContext, AgentResponse
from app.schemas.modules import ModuleCard
from app.services.modules.base import build_placeholder_response


def run_zoomseal_investigator(context: AgentExecutionContext, module: ModuleCard) -> AgentResponse:
    return build_placeholder_response(
        module=module,
        context=context,
        assistant_message=(
            "ZoomSeal Investigator is active. "
            "Fine-detail visual inspection is not connected yet, but the region-focused workflow is ready."
        ),
        module_family="fine_detail_inspection",
        next_backend_step="connect focused visual region analysis and evidence inspection",
        reasoning_text="Recognized this as a fine-detail visual inspection workflow.",
        execution_text="Dispatched request to ZoomSeal Investigator module handler.",
        validation_text="Prepared region-inspection placeholder flow for future visual evidence analysis.",
    )