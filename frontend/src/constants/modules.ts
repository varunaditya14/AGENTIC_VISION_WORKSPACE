export interface ModuleCardConfig {
  key: string;
  title: string;
  subtitle: string;
  description: string;
  starterPrompt: string;
}

export const MODULES: ModuleCardConfig[] = [
  {
    key: "ledger_lens",
    title: "LedgerLens",
    subtitle: "Structured document extraction",
    description:
      "Extract invoice fields, vendor details, dates, totals, currency, and line items from uploaded documents.",
    starterPrompt: "Extract the key fields from this uploaded document",
  },
  {
    key: "lineiq_auditor",
    title: "LineIQ Auditor",
    subtitle: "Count, compute, and validate tables",
    description:
      "Validate subtotal and total math, count line items, and surface mismatches or suspicious numeric inconsistencies.",
    starterPrompt:
      "Check whether the subtotal and total are mathematically correct in this invoice",
  },
  {
    key: "proofmark_inspector",
    title: "ProofMark Inspector",
    subtitle: "Authenticity and trust signal review",
    description:
      "Inspect the document for completeness, suspicious patterns, stamps, signatures, and authenticity signals.",
    starterPrompt:
      "Check this document for missing trust signals, suspicious fields, or authenticity concerns",
  },
  {
    key: "matchbridge_verifier",
    title: "MatchBridge Verifier",
    subtitle: "Cross-document comparison",
    description:
      "Compare two related documents and identify mismatches in parties, dates, amounts, identifiers, and records.",
    starterPrompt:
      "Compare these two documents and identify any mismatches or reconciliation issues",
  },
  {
    key: "zoomseal_investigator",
    title: "ZoomSeal Investigator",
    subtitle: "Fine detail visual inspection",
    description:
      "Inspect signatures, seals, labels, serial numbers, handwriting, and visual micro-details in the document.",
    starterPrompt:
      "Inspect the fine visual details in this document and highlight any important evidence",
  },
  {
    key: "docupilot_assistant",
    title: "DocuPilot Assistant",
    subtitle: "General document copilot",
    description:
      "Summarize, explain, and answer open-ended questions about uploaded documents in a flexible chat-style flow.",
    starterPrompt: "Summarize this uploaded document and explain the important parts",
  },
];