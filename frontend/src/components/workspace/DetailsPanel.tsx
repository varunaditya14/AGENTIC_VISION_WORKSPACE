import { useState } from "react";

interface DetailsPanelProps {
  thoughtText: string;
  executionTitle?: string;
  executionText: string;
  outputText: string;
}

export function DetailsPanel({
  thoughtText,
  executionTitle = "Executable Code (PYTHON)",
  executionText,
  outputText,
}: DetailsPanelProps) {
  return (
    <div className="result-panel">
      <div className="result-panel-header">
        <h3>Details</h3>
      </div>

      <div className="details-stack">
        <DetailsAccordion
          title="Thought Process"
          tone="thought"
          badge="Thinking"
          defaultOpen={false}
        >
          <div className="details-thought-body">
            <div className="details-thought-heading">Analysis path</div>
            <p>{thoughtText}</p>
          </div>
        </DetailsAccordion>

        <DetailsAccordion
          title={executionTitle}
          tone="code"
          badge="Steps"
          defaultOpen={true}
        >
          <pre className="details-code-block">{executionText}</pre>
        </DetailsAccordion>

        <DetailsAccordion
          title="Output Result"
          tone="result"
          badge="Success"
          defaultOpen={false}
        >
          <div className="details-result-body">
            <p>{outputText}</p>
          </div>
        </DetailsAccordion>
      </div>
    </div>
  );
}

interface DetailsAccordionProps {
  title: string;
  tone: "thought" | "code" | "result";
  badge: string;
  defaultOpen?: boolean;
  children: React.ReactNode;
}

function DetailsAccordion({
  title,
  tone,
  badge,
  defaultOpen = false,
  children,
}: DetailsAccordionProps) {
  const [open, setOpen] = useState(defaultOpen);

  return (
    <div className={`details-accordion ${tone} ${open ? "open" : ""}`}>
      <button
        type="button"
        className="details-accordion-trigger"
        onClick={() => setOpen((prev) => !prev)}
      >
        <div className="details-accordion-left">
          <span className={`details-chevron ${open ? "open" : ""}`}>⌄</span>
          <span className="details-accordion-title">{title}</span>
        </div>

        <span className={`details-badge ${tone}`}>{badge}</span>
      </button>

      <div className="details-accordion-content-wrap">
        <div className="details-accordion-content">{children}</div>
      </div>
    </div>
  );
}