import { useState } from "react";
import type { TraceBlock } from "../../types/agent";

interface TraceBlockListProps {
  traceBlocks: TraceBlock[];
}

export function TraceBlockList({ traceBlocks }: TraceBlockListProps) {
  return (
    <div className="result-panel">
      <div className="result-panel-header">
        <h3>Details</h3>
      </div>

      <div className="smooth-accordion-list">
        {traceBlocks.map((block, index) => (
          <SmoothTraceItem key={`${block.title}-${index}`} block={block} />
        ))}
      </div>
    </div>
  );
}

function SmoothTraceItem({ block }: { block: TraceBlock }) {
  const [open, setOpen] = useState(Boolean(block.expanded_by_default));

  return (
    <div className={`smooth-accordion-item ${open ? "open" : ""}`}>
      <button
        type="button"
        className="smooth-accordion-trigger"
        onClick={() => setOpen((prev) => !prev)}
      >
        <div className="smooth-accordion-left">
          <span className={`chevron ${open ? "open" : ""}`}>⌄</span>
          <span className="smooth-accordion-title">{block.title}</span>
        </div>

        <span className={`trace-status-pill ${mapStatusClass(block.status)}`}>
          {block.status ?? "info"}
        </span>
      </button>

      <div className="smooth-accordion-content-wrap">
        <div className="smooth-accordion-content">
          <pre className="details-code-block">{block.content}</pre>
        </div>
      </div>
    </div>
  );
}

function mapStatusClass(status?: TraceBlock["status"]): string {
  if (status === "success") return "success";
  if (status === "warning") return "warning";
  if (status === "error") return "error";
  return "info";
}