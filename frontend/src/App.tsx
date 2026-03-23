import { useMemo, useState } from "react";
import { MODULES } from "./constants/modules";
import { HomePage } from "./pages/HomePage";
import { WorkspacePage } from "./pages/WorkspacePage";

function App() {
  const [selectedModuleKey, setSelectedModuleKey] = useState<string | null>(null);

  const selectedModule = useMemo(
    () => MODULES.find((module) => module.key === selectedModuleKey) ?? null,
    [selectedModuleKey]
  );

  if (!selectedModule) {
    return <HomePage modules={MODULES} onSelectModule={setSelectedModuleKey} />;
  }

  return (
    <WorkspacePage
      module={selectedModule}
      onBack={() => setSelectedModuleKey(null)}
    />
  );
}

export default App;