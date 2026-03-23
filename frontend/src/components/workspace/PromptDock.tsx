interface PromptDockProps {
  file: File | null;
  prompt: string;
  loading: boolean;
  onFileChange: (file: File | null) => void;
  onPromptChange: (value: string) => void;
  onSubmit: () => void;
}

export function PromptDock({
  file,
  prompt,
  loading,
  onFileChange,
  onPromptChange,
  onSubmit,
}: PromptDockProps) {
  return (
    <div className="prompt-dock-outer">
      <div className="prompt-dock">
        <div className="prompt-dock-top">
          <label className="attach-pill">
            <input
              type="file"
              accept=".pdf,image/*"
              onChange={(event) => {
                const selectedFile = event.target.files?.[0] ?? null;
                onFileChange(selectedFile);
              }}
            />
            <span className="attach-pill-icon">＋</span>
            <span>{file ? "Change file" : "Attach file"}</span>
          </label>

          {file ? (
            <div className="attached-file-chip">
              <span className="attached-file-name">{file.name}</span>
              <span className="attached-file-size">
                {Math.round(file.size / 1024)} KB
              </span>
            </div>
          ) : null}
        </div>

        <div className="prompt-dock-input-row">
          <textarea
            value={prompt}
            onChange={(event) => onPromptChange(event.target.value)}
            placeholder="Ask a document question or run the module task..."
            rows={3}
            disabled={loading}
          />
          <button
            type="button"
            className="send-button"
            onClick={onSubmit}
            disabled={loading || !prompt.trim() || !file}
            aria-label="Run analysis"
          >
            {loading ? "..." : "➜"}
          </button>
        </div>
      </div>
    </div>
  );
}