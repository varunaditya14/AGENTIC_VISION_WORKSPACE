import { useState } from "react";
import type { ModuleCardConfig } from "../constants/modules";
import { MODULES } from "../constants/modules";
import { PageShell } from "../components/ui/PageShell";
import { ModuleCard } from "../components/usecases/ModuleCard";
import { PromptDock } from "../components/workspace/PromptDock";

interface HomePageProps {
  onSelectModule: (module: ModuleCardConfig) => void;
  onSubmitAgentPrompt: (prompt: string, file: File | null) => void;
}

export function HomePage({
  onSelectModule,
  onSubmitAgentPrompt,
}: HomePageProps) {
  const [prompt, setPrompt] = useState("");
  const [file, setFile] = useState<File | null>(null);

  function handleSubmit() {
    if (!prompt.trim()) return;
    onSubmitAgentPrompt(prompt, file);
  }

  return (
    <PageShell>
      <div className="home-page">
        <section className="hero-open">
          <div className="hero-open-label">AGENTIC VISION WORKSPACE</div>
          <h1 className="hero-open-title">
            Document intelligence built around focused workflows
          </h1>
        </section>

        <section className="module-section home-module-section">
          <div className="section-heading-block centered">
            <h2>Example workflow</h2>
            <p>
              Choose any example below, or use the agent bar at the bottom to
              start with your own task.
            </p>
          </div>

          <div className="module-grid">
            {MODULES.map((module) => (
              <ModuleCard
                key={module.key}
                module={module}
                onClick={() => onSelectModule(module)}
              />
            ))}
          </div>
        </section>
      </div>

      <PromptDock
        file={file}
        prompt={prompt}
        loading={false}
        variant="home-floating"
        requireFile={false}
        submitLabel="Open agent"
        placeholder="Ask anything about extraction, totals, signatures, comparison, or document summary..."
        onFileChange={setFile}
        onPromptChange={setPrompt}
        onSubmit={handleSubmit}
      />
    </PageShell>
  );
}