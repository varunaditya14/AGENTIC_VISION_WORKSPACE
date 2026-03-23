interface PromptDockProps {
  file: File | null;
  prompt: string;
  loading: boolean;
  onFileChange: (file: File | null) => void;
  onPromptChange: (value: string) => void;
  onSubmit: () => void;
  variant?: "workspace" | "home-floating";
  requireFile?: boolean;
  submitLabel?: string;
  placeholder?: string;
}

export function PromptDock({
  file,
  prompt,
  loading,
  onFileChange,
  onPromptChange,
  onSubmit,
  variant = "workspace",
  requireFile = true,
  submitLabel = "Run",
  placeholder = "Ask a document question or run the module task...",
}: PromptDockProps) {
  const isDisabled =
    loading || !prompt.trim() || (requireFile ? !file : false);

  const attachedLabel = file
    ? `Attached: ${file.name}`
    : requireFile
    ? ""
    : "";

  return (
    <div
      className={`prompt-dock-outer ${
        variant === "home-floating" ? "home-floating-variant" : "workspace-floating-variant"
      }`}
    >
      <div
        className={`prompt-dock ${
          variant === "home-floating" ? "home-floating-variant" : "workspace-floating-variant"
        }`}
      >
        <div className="floating-agent-bar">
          <label
            className="floating-attach-button"
            title={file ? "Change file" : "Attach file"}
          >
            <input
              type="file"
              accept=".pdf,image/*"
              onChange={(event) => {
                const selectedFile = event.target.files?.[0] ?? null;
                onFileChange(selectedFile);
              }}
            />
            <span className="floating-attach-icon">＋</span>
          </label>

          <div className="floating-agent-input-wrap">
            <input
              type="text"
              value={prompt}
              onChange={(event) => onPromptChange(event.target.value)}
              placeholder={placeholder}
              disabled={loading}
              className="floating-agent-input"
              onKeyDown={(event) => {
                if (event.key === "Enter" && !isDisabled) {
                  event.preventDefault();
                  onSubmit();
                }
              }}
            />
            <div className="floating-agent-subtext">{attachedLabel}</div>
          </div>

          <button
            type="button"
            className="floating-send-button"
            onClick={onSubmit}
            disabled={isDisabled}
            aria-label={submitLabel}
            title={submitLabel}
          >
            {loading ? "..." : "➜"}
          </button>
        </div>
      </div>
    </div>
  );
}