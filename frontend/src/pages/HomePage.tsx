import type { ModuleCardConfig } from "../constants/modules";
import { MODULES } from "../constants/modules";
import { PageShell } from "../components/ui/PageShell";
import { ModuleCard } from "../components/usecases/ModuleCard";

interface HomePageProps {
  onSelectModule: (module: ModuleCardConfig) => void;
}

export function HomePage({ onSelectModule }: HomePageProps) {
  return (
    <PageShell>
      <div className="home-page">
        <section className="hero-open">
          <div className="hero-open-label">AGENTIC VISION WORKSPACE</div>
          <h1 className="hero-open-title">
            Document intelligence built around focused workflows
          </h1>
        </section>

        <section className="module-section">
          <div className="section-heading-block centered">
            <h2>Choose a workspace module</h2>
            <p>Pick a module below to try the document workflow demo.</p>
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
    </PageShell>
  );
}