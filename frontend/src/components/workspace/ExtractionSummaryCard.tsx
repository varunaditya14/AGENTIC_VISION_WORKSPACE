interface ExtractionSummaryCardProps {
  extractedFields: Record<string, unknown>;
}

const FIELD_LABELS: Record<string, string> = {
  vendor_name: "Vendor",
  invoice_number: "Invoice Number",
  invoice_date: "Invoice Date",
  customer_name: "Customer",
  billing_address: "Billing Address",
  shipping_address: "Shipping Address",
  subtotal: "Subtotal",
  tax: "Tax",
  total: "Total",
  currency: "Currency",
  payment_terms: "Payment Terms",
};

export function ExtractionSummaryCard({
  extractedFields,
}: ExtractionSummaryCardProps) {
  const lineItems = Array.isArray(extractedFields.line_items)
    ? extractedFields.line_items
    : [];

  const visibleFields = Object.entries(extractedFields).filter(
    ([key]) => key !== "line_items"
  );

  return (
    <div className="result-panel">
      <div className="result-panel-header">
        <h3>Structured extraction</h3>
      </div>

      <div className="field-grid">
        {visibleFields.map(([key, value]) => (
          <div key={key} className="field-card">
            <div className="field-label">{FIELD_LABELS[key] ?? key}</div>
            <div className="field-value">
              {formatValue(value) || "Not found"}
            </div>
          </div>
        ))}
      </div>

      {lineItems.length ? (
        <div className="subpanel">
          <h4>Line items</h4>
          <div className="line-items-list">
            {lineItems.map((item, index) => {
              const line = item as Record<string, unknown>;
              return (
                <div key={index} className="line-item-card">
                  <div className="line-item-title">
                    {formatValue(line.description) || `Line ${index + 1}`}
                  </div>
                  <div className="line-item-meta">
                    <span>Qty: {formatValue(line.quantity) || "-"}</span>
                    <span>Unit: {formatValue(line.unit_price) || "-"}</span>
                    <span>Total: {formatValue(line.line_total) || "-"}</span>
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      ) : null}
    </div>
  );
}

function formatValue(value: unknown): string {
  if (value === null || value === undefined || value === "") return "";
  if (typeof value === "string") return value;
  if (typeof value === "number" || typeof value === "boolean") return String(value);
  return "";
}