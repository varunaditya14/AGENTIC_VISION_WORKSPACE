from collections.abc import Callable

from app.schemas.agent import AgentExecutionContext, AgentResponse
from app.schemas.modules import ModuleCard
from app.services.modules.docupilot_assistant import run_docupilot_assistant
from app.services.modules.ledger_lens import run_ledger_lens
from app.services.modules.lineiq_auditor import run_lineiq_auditor
from app.services.modules.matchbridge_verifier import run_matchbridge_verifier
from app.services.modules.proofmark_inspector import run_proofmark_inspector
from app.services.modules.zoomseal_investigator import run_zoomseal_investigator

ModuleHandler = Callable[[AgentExecutionContext, ModuleCard], AgentResponse]


MODULE_HANDLER_REGISTRY: dict[str, ModuleHandler] = {
    "ledger_lens": run_ledger_lens,
    "lineiq_auditor": run_lineiq_auditor,
    "proofmark_inspector": run_proofmark_inspector,
    "matchbridge_verifier": run_matchbridge_verifier,
    "zoomseal_investigator": run_zoomseal_investigator,
    "docupilot_assistant": run_docupilot_assistant,
}


def get_module_handler(module_key: str) -> ModuleHandler | None:
    return MODULE_HANDLER_REGISTRY.get(module_key)