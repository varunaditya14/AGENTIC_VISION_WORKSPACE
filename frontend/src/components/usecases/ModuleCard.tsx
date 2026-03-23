import type { ModuleCardConfig } from "../../constants/modules";

interface ModuleCardProps {
  module: ModuleCardConfig;
  onClick: (moduleKey: string) => void;
}

export function ModuleCard({ module, onClick }: ModuleCardProps) {
  return (
    <button
      type="button"
      className="module-card"
      onClick={() => onClick(module.key)}
    >
      <div className="module-card-top">
        <div className="module-card-icon">{module.title.charAt(0)}</div>
        <div>
          <h3>{module.title}</h3>
          <p className="module-subtitle">{module.subtitle}</p>
        </div>
      </div>
      <p className="module-description">{module.description}</p>
      <div className="module-card-footer">
        <span>Open workspace</span>
      </div>
    </button>
  );
}