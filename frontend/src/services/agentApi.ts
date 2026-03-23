import { env } from "../config/env";
import type { AgentResponse } from "../types/agent";

export interface SendAgentRequestInput {
  moduleKey: string;
  prompt: string;
  file: File;
  chatHistoryJson?: string;
}

export async function sendAgentRequestWithFile(
  input: SendAgentRequestInput
): Promise<AgentResponse> {
  const formData = new FormData();
  formData.append("module_key", input.moduleKey);
  formData.append("prompt", input.prompt);
  formData.append("chat_history_json", input.chatHistoryJson ?? "");
  formData.append("file", input.file);

  const response = await fetch(`${env.apiBaseUrl}/agent/respond-with-file`, {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    let message = `Request failed with status ${response.status}`;
    try {
      const errorData = await response.json();
      message = errorData?.detail?.[0]?.msg || errorData?.error || message;
    } catch {
      // ignore json parse failure
    }
    throw new Error(message);
  }

  return response.json();
}