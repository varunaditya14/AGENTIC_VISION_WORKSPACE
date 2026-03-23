from app.schemas.modules import ModuleCapability, ModuleCard, StarterPrompt


MODULE_CATALOG: list[ModuleCard] = [
    ModuleCard(
        key="ledger_lens",
        title="LedgerLens",
        subtitle="Structured document extraction",
        description=(
            "Extracts key business fields from invoices, receipts, forms, and similar documents "
            "while still supporting related follow-up questions."
        ),
        input_mode="single_file",
        accepted_file_types=["pdf", "image"],
        supports_follow_up_questions=True,
        supports_multi_file=False,
        starter_prompts=[
            StarterPrompt(
                title="Extract invoice fields",
                prompt="Extract the key fields from this invoice, including vendor, invoice number, date, subtotal, tax, total, and line items.",
            ),
            StarterPrompt(
                title="Summarize this document",
                prompt="Summarize this document and highlight the most important business fields.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Field Extraction",
                description="Pulls structured values like invoice number, dates, totals, and addresses.",
            ),
            ModuleCapability(
                title="Line Item Reading",
                description="Identifies item descriptions, quantities, unit prices, and line totals.",
            ),
        ],
    ),
    ModuleCard(
        key="lineiq_auditor",
        title="LineIQ Auditor",
        subtitle="Count, compute, and validate tables",
        description=(
            "Audits numeric consistency in tables and financial sections by counting rows, "
            "recomputing totals, and identifying mismatches."
        ),
        input_mode="single_file",
        accepted_file_types=["pdf", "image"],
        supports_follow_up_questions=True,
        supports_multi_file=False,
        starter_prompts=[
            StarterPrompt(
                title="Audit totals",
                prompt="Count the line items, recompute the subtotal, and tell me whether the printed total is correct.",
            ),
            StarterPrompt(
                title="Find suspicious rows",
                prompt="Inspect the table and identify any rows that look inconsistent or suspicious.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Row and Column Counting",
                description="Counts tabular entries and helps validate document structure.",
            ),
            ModuleCapability(
                title="Arithmetic Validation",
                description="Checks whether printed totals align with computed totals.",
            ),
        ],
    ),
    ModuleCard(
        key="proofmark_inspector",
        title="ProofMark Inspector",
        subtitle="Trust signal and authenticity review",
        description=(
            "Inspects documents for trust indicators like stamps, signatures, missing fields, "
            "and suspicious inconsistencies."
        ),
        input_mode="single_file",
        accepted_file_types=["pdf", "image"],
        supports_follow_up_questions=True,
        supports_multi_file=False,
        starter_prompts=[
            StarterPrompt(
                title="Check authenticity indicators",
                prompt="Inspect this document for trust signals like signatures, stamps, or anything suspicious.",
            ),
            StarterPrompt(
                title="Review completeness",
                prompt="Tell me whether this document looks complete and highlight any missing or suspicious parts.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Stamp and Signature Review",
                description="Looks for visible trust markers and related evidence.",
            ),
            ModuleCapability(
                title="Risk Highlighting",
                description="Flags suspicious missing fields or mismatched details.",
            ),
        ],
    ),
    ModuleCard(
        key="matchbridge_verifier",
        title="MatchBridge Verifier",
        subtitle="Compare two related documents",
        description=(
            "Compares two related documents and checks whether they belong to the same transaction, "
            "shipment, or business event."
        ),
        input_mode="multi_file",
        accepted_file_types=["pdf", "image"],
        supports_follow_up_questions=True,
        supports_multi_file=True,
        starter_prompts=[
            StarterPrompt(
                title="Compare both documents",
                prompt="Compare these two documents and tell me whether they refer to the same transaction.",
            ),
            StarterPrompt(
                title="Highlight mismatches",
                prompt="Compare the sender, receiver, amounts, dates, and references, then list the mismatches.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Cross-Document Comparison",
                description="Compares key fields across two uploaded documents.",
            ),
            ModuleCapability(
                title="Mismatch Summary",
                description="Explains which fields align and which need manual review.",
            ),
        ],
    ),
    ModuleCard(
        key="zoomseal_investigator",
        title="ZoomSeal Investigator",
        subtitle="Fine-detail evidence inspection",
        description=(
            "Performs focused inspection of targeted visual regions such as seals, signatures, "
            "handwritten notes, labels, or serials."
        ),
        input_mode="single_file",
        accepted_file_types=["pdf", "image"],
        supports_follow_up_questions=True,
        supports_multi_file=False,
        starter_prompts=[
            StarterPrompt(
                title="Inspect fine details",
                prompt="Inspect the fine details in this document and tell me if you see any important visual evidence.",
            ),
            StarterPrompt(
                title="Review marked region",
                prompt="Focus on the bottom-right region and tell me whether the seal or signature looks clear.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Region-Focused Inspection",
                description="Supports targeted inspection of specific visual areas.",
            ),
            ModuleCapability(
                title="Evidence Clarification",
                description="Explains what is visible in small or important regions.",
            ),
        ],
    ),
    ModuleCard(
        key="docupilot_assistant",
        title="DocuPilot Assistant",
        subtitle="General document copilot",
        description=(
            "Acts as a flexible conversational assistant for uploaded documents, including summaries, "
            "clarifications, and open-ended follow-up questions."
        ),
        input_mode="single_file",
        accepted_file_types=["pdf", "image", "text"],
        supports_follow_up_questions=True,
        supports_multi_file=False,
        starter_prompts=[
            StarterPrompt(
                title="Summarize this document",
                prompt="Summarize this document in simple business terms.",
            ),
            StarterPrompt(
                title="Explain important fields",
                prompt="Explain the most important fields in this document and what I should review first.",
            ),
        ],
        capabilities=[
            ModuleCapability(
                title="Document Summary",
                description="Provides quick summaries and business-focused explanations.",
            ),
            ModuleCapability(
                title="Open-Ended Q&A",
                description="Answers general questions about uploaded document content.",
            ),
        ],
    ),
]


def get_module_catalog() -> list[ModuleCard]:
    return MODULE_CATALOG


def get_module_by_key(module_key: str) -> ModuleCard | None:
    for module in MODULE_CATALOG:
        if module.key == module_key:
            return module
    return None