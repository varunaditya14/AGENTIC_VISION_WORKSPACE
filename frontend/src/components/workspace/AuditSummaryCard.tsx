interface AuditSummaryCardProps {
  audit: Record<string, unknown>;
}

export function AuditSummaryCard({ audit }: AuditSummaryCardProps) {
  const subtotalMatches = Boolean(audit.subtotal_matches);
  const totalMatches = Boolean(audit.total_matches);

  return (
    <div className="result-panel">
      <div className="result-panel-header">
        <h3>Numeric audit</h3>
        <div
          className={`audit-status-pill ${
            subtotalMatches && totalMatches ? "pass" : "warn"
          }`}
        >
          {subtotalMatches && totalMatches ? "Passed" : "Needs review"}
        </div>
      </div>

      <div className="audit-grid">
        <div className="audit-metric-card">
          <div className="audit-metric-label">Computed subtotal</div>
          <div className="audit-metric-value">
            {formatValue(audit.computed_subtotal)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Printed subtotal</div>
          <div className="audit-metric-value">
            {formatValue(audit.printed_subtotal)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Expected total</div>
          <div className="audit-metric-value">
            {formatValue(audit.expected_total)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Printed total</div>
          <div className="audit-metric-value">
            {formatValue(audit.printed_total)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Subtotal difference</div>
          <div className="audit-metric-value">
            {formatValue(audit.subtotal_difference)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Total difference</div>
          <div className="audit-metric-value">
            {formatValue(audit.total_difference)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Line item count</div>
          <div className="audit-metric-value">
            {formatValue(audit.line_item_count)}
          </div>
        </div>

        <div className="audit-metric-card">
          <div className="audit-metric-label">Tax</div>
          <div className="audit-metric-value">{formatValue(audit.tax)}</div>
        </div>
      </div>

      <div className="audit-check-list">
        <div className={`audit-check ${subtotalMatches ? "ok" : "warn"}`}>
          Subtotal check: {subtotalMatches ? "Matched" : "Mismatch"}
        </div>
        <div className={`audit-check ${totalMatches ? "ok" : "warn"}`}>
          Total check: {totalMatches ? "Matched" : "Mismatch"}
        </div>
      </div>
    </div>
  );
}

function formatValue(value: unknown): string {
  if (value === null || value === undefined || value === "") return "-";
  return String(value);
}