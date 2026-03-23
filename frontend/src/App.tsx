import { useMemo, useState } from "react";
import { MODULES, type ModuleCardConfig } from "./constants/modules";
import { HomePage } from "./pages/HomePage";
import { WorkspacePage } from "./pages/WorkspacePage";

type WorkspaceLaunchSource = "homepage_agent" | "module_demo";

interface WorkspaceLaunchState {
  module: ModuleCardConfig;
  initialPrompt: string;
  initialFile: File | null;
  source: WorkspaceLaunchSource;
}

function App() {
  const [workspaceState, setWorkspaceState] =
    useState<WorkspaceLaunchState | null>(null);

  const defaultAssistantModule = useMemo(
    () =>
      MODULES.find((module) => module.key === "docupilot_assistant") ?? MODULES[0],
    []
  );

  function handleOpenModule(module: ModuleCardConfig) {
    setWorkspaceState({
      module,
      initialPrompt: module.starterPrompt,
      initialFile: null,
      source: "module_demo",
    });
  }

  function handleHomeAgentSubmit(prompt: string, file: File | null) {
    const trimmedPrompt = prompt.trim();

    if (!trimmedPrompt) return;

    const inferredModule = inferModuleFromPrompt(trimmedPrompt) ?? defaultAssistantModule;

    setWorkspaceState({
      module: inferredModule,
      initialPrompt: trimmedPrompt,
      initialFile: file,
      source: "homepage_agent",
    });
  }

  if (!workspaceState) {
    return (
      <HomePage
        onSelectModule={handleOpenModule}
        onSubmitAgentPrompt={handleHomeAgentSubmit}
      />
    );
  }

  return (
    <WorkspacePage
      module={workspaceState.module}
      initialPrompt={workspaceState.initialPrompt}
      initialFile={workspaceState.initialFile}
      source={workspaceState.source}
      onBack={() => setWorkspaceState(null)}
    />
  );
}

function inferModuleFromPrompt(prompt: string): ModuleCardConfig | null {
  const value = prompt.toLowerCase();

  if (
    hasAny(value, [
      "extract",
      "invoice field",
      "vendor",
      "invoice number",
      "invoice date",
      "line item",
      "currency",
      "ledger",
    ])
  ) {
    return MODULES.find((module) => module.key === "ledger_lens") ?? null;
  }

  if (
    hasAny(value, [
      "subtotal",
      "total",
      "math",
      "validate",
      "calculation",
      "count",
      "audit",
      "sum",
      "mismatch",
      "numeric",
    ])
  ) {
    return MODULES.find((module) => module.key === "lineiq_auditor") ?? null;
  }

  if (
    hasAny(value, [
      "signature",
      "stamp",
      "authentic",
      "authenticity",
      "fraud",
      "trust",
      "proof",
      "suspicious field",
    ])
  ) {
    return MODULES.find((module) => module.key === "proofmark_inspector") ?? null;
  }

  if (
    hasAny(value, [
      "compare",
      "comparison",
      "match",
      "reconcile",
      "difference",
      "mismatch across",
      "two documents",
    ])
  ) {
    return MODULES.find((module) => module.key === "matchbridge_verifier") ?? null;
  }

  if (
    hasAny(value, [
      "zoom",
      "fine detail",
      "seal",
      "serial",
      "label",
      "handwriting",
      "micro",
      "small detail",
    ])
  ) {
    return MODULES.find((module) => module.key === "zoomseal_investigator") ?? null;
  }

  if (
    hasAny(value, [
      "summarize",
      "summary",
      "explain",
      "question",
      "help me understand",
      "document",
    ])
  ) {
    return MODULES.find((module) => module.key === "docupilot_assistant") ?? null;
  }

  return MODULES.find((module) => module.key === "docupilot_assistant") ?? null;
}

function hasAny(value: string, keywords: string[]) {
  return keywords.some((keyword) => value.includes(keyword));
}

export default App;