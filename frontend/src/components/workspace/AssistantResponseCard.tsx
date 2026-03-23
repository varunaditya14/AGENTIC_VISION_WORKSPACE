interface AssistantResponseCardProps {
  message: string;
}

export function AssistantResponseCard({
  message,
}: AssistantResponseCardProps) {
  return (
    <div className="card">
      <h3>Assistant response</h3>
      <p className="assistant-message">{message}</p>
    </div>
  );
}