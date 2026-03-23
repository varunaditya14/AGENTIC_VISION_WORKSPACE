import { useMemo, useState } from "react";
import type { ModuleCardConfig } from "../constants/modules";
import type { AgentResponse, ToolExecution, TraceBlock } from "../types/agent";
import { sendAgentRequestWithFile } from "../services/agentApi";
import { PageShell } from "../components/ui/PageShell";
import { ExtractionSummaryCard } from "../components/workspace/ExtractionSummaryCard";
import { AuditSummaryCard } from "../components/workspace/AuditSummaryCard";
import { DetailsPanel } from "../components/workspace/DetailsPanel";
import { AttachmentList } from "../components/workspace/AttachmentList";
import { PromptDock } from "../components/workspace/PromptDock";

interface WorkspacePageProps {
  module: ModuleCardConfig;
  onBack: () => void;
}

export function WorkspacePage({ module, onBack }: WorkspacePageProps) {
  const [file, setFile] = useState<File | null>(null);
  const [prompt, setPrompt] = useState(module.starterPrompt);
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<AgentResponse | null>(null);
  const [error, setError] = useState("");

  const extractedFields = useMemo(() => {
    if (!response?.structured_output) return null;
    const maybe = response.structured_output["extracted_fields"];
    return maybe && typeof maybe === "object"
      ? (maybe as Record<string, unknown>)
      : null;
  }, [response]);

  const audit = useMemo(() => {
    if (!response?.structured_output) return null;
    const maybe = response.structured_output["audit"];
    return maybe && typeof maybe === "object"
      ? (maybe as Record<string, unknown>)
      : null;
  }, [response]);

  const detailsModel = useMemo(
    () =>
      buildDetailsModel(
        response?.trace_blocks ?? [],
        response?.assistant_message ?? "",
        response?.tool_execution ?? null
      ),
    [response]
  );

  async function handleRun() {
    if (!file) {
      setError("Please upload a file before running the analysis.");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const result = await sendAgentRequestWithFile({
        moduleKey: module.key,
        prompt,
        file,
        chatHistoryJson: "",
      });
      setResponse(result);
    } catch (err) {
      const message =
        err instanceof Error ? err.message : "Something went wrong.";
      setError(message);
      setResponse(null);
    } finally {
      setLoading(false);
    }
  }

  return (
    <PageShell>
      <div className="workspace-shell">
        <div className="workspace-header">
          <button type="button" className="ghost-button" onClick={onBack}>
            ← Back
          </button>

          <div className="workspace-title-block">
            <div className="eyebrow">Workspace</div>
            <h1>{module.title}</h1>
            <p>{module.description}</p>
          </div>
        </div>

        <div className="workspace-center-column">
          {!response && !loading ? (
            <div className="welcome-panel">
              <div className="welcome-chip">{module.subtitle}</div>
              <h2>Upload a document and start a focused review</h2>
              <p>
                The main answer appears first. Process steps and attachment preview
                stay collapsed until you open them.
              </p>
            </div>
          ) : null}

          {error ? <div className="error-banner">{error}</div> : null}

          {response ? (
            <div className="response-stack">
              <div className="answer-card">
                <div className="answer-card-label">Output</div>
                <div className="answer-card-text">
                  {response.assistant_message}
                </div>
              </div>

              {module.key === "ledger_lens" && extractedFields ? (
                <ExtractionSummaryCard extractedFields={extractedFields} />
              ) : null}

              {module.key === "lineiq_auditor" && audit ? (
                <AuditSummaryCard audit={audit} />
              ) : null}

              <DetailsPanel
                thoughtText={detailsModel.thoughtText}
                executionTitle={detailsModel.executionTitle}
                executionText={detailsModel.executionText}
                outputText={detailsModel.outputText}
              />

              {file ? <AttachmentList file={file} /> : null}
            </div>
          ) : null}

          {loading ? (
            <div className="answer-card loading-card">
              <div className="answer-card-label">Running</div>
              <div className="loading-line" />
              <div className="loading-line short" />
            </div>
          ) : null}
        </div>

        <PromptDock
          file={file}
          prompt={prompt}
          loading={loading}
          onFileChange={setFile}
          onPromptChange={setPrompt}
          onSubmit={handleRun}
        />
      </div>
    </PageShell>
  );
}

function buildDetailsModel(
  traceBlocks: TraceBlock[],
  assistantMessage: string,
  toolExecution: ToolExecution | null
) {
  const thought = traceBlocks.find(
    (block) =>
      block.kind === "thought_process" ||
      block.title.toLowerCase().includes("reason")
  );

  const result = traceBlocks.find(
    (block) =>
      block.kind === "execution_result" ||
      block.title.toLowerCase().includes("result")
  );

  const thoughtText =
    thought?.content ||
    "The system identified the module type, understood the uploaded document context, and prepared the analysis flow.";

  const executionTitle =
    toolExecution?.code_label?.trim() || "Executable Code (PYTHON)";

  const executionText =
    toolExecution?.code_text?.trim() ||
    buildExecutionFallback(traceBlocks);

  const outputText =
    toolExecution?.result_text?.trim() ||
    result?.content ||
    assistantMessage ||
    "Analysis completed successfully.";

  return {
    thoughtText,
    executionTitle,
    executionText,
    outputText,
  };
}

function buildExecutionFallback(traceBlocks: TraceBlock[]) {
  const executionBlocks = traceBlocks.filter(
    (block) =>
      block.kind === "tool_execution" || block.kind === "validation_logic"
  );

  if (executionBlocks.length > 0) {
    return executionBlocks
      .map(
        (block, index) =>
          `${index + 1}. ${block.title}\n${indentMultiline(block.content, 3)}`
      )
      .join("\n\n");
  }

  return [
    "1. Prepared the uploaded file.",
    "2. Sent the document to the analysis pipeline.",
    "3. Processed the response into structured output.",
  ].join("\n");
}

function indentMultiline(value: string, spaces: number) {
  const indent = " ".repeat(spaces);
  return value
    .split("\n")
    .map((line) => `${indent}${line}`)
    .join("\n");
}