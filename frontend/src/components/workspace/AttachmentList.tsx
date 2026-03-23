import { useEffect, useMemo, useState } from "react";

interface AttachmentListProps {
  file: File;
}

export function AttachmentList({ file }: AttachmentListProps) {
  const [open, setOpen] = useState(false);

  const previewUrl = useMemo(() => URL.createObjectURL(file), [file]);

  useEffect(() => {
    return () => {
      URL.revokeObjectURL(previewUrl);
    };
  }, [previewUrl]);

  const isImage = file.type.startsWith("image/");
  const isPdf =
    file.type === "application/pdf" || file.name.toLowerCase().endsWith(".pdf");

  return (
    <div className="result-panel">
      <div className="details-accordion attachment-accordion open-lite">
        <button
          type="button"
          className="details-accordion-trigger"
          onClick={() => setOpen((prev) => !prev)}
        >
          <div className="details-accordion-left">
            <span className={`details-chevron ${open ? "open" : ""}`}>⌄</span>
            <span className="details-accordion-title">Attachments</span>
          </div>

          <span className="details-badge attachment">1</span>
        </button>

        <div className={`attachment-collapse ${open ? "open" : ""}`}>
          <div className="attachment-preview-shell">
            <div className="attachment-preview-meta">
              <div className="attachment-preview-name">{file.name}</div>
              <div className="attachment-preview-submeta">
                <span>{file.type || "Unknown type"}</span>
                <span>{Math.round(file.size / 1024)} KB</span>
              </div>
            </div>

            <div className="attachment-preview-frame">
              {isImage ? (
                <img
                  src={previewUrl}
                  alt={file.name}
                  className="attachment-preview-image"
                />
              ) : isPdf ? (
                <iframe
                  src={previewUrl}
                  title={file.name}
                  className="attachment-preview-pdf"
                />
              ) : (
                <div className="attachment-preview-fallback">
                  Preview is not available for this file type.
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}