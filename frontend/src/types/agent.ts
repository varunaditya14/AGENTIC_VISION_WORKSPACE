export type TraceStatus = "info" | "success" | "warning" | "error";

export type TraceKind =
  | "thought_process"
  | "tool_execution"
  | "validation_logic"
  | "execution_result"
  | "structured_output";

export interface TraceBlock {
  kind: TraceKind;
  title: string;
  content: string;
  status?: TraceStatus;
  expanded_by_default?: boolean;
}

export interface AttachmentMetadata {
  filename: string;
  content_type: string;
  size_bytes?: number | null;
}

export interface ToolExecution {
  code_label: string;
  code_text: string;
  result_text: string;
}

export interface AgentResponse {
  success: boolean;
  module_key: string;
  module_title: string;
  assistant_message: string;
  structured_output: Record<string, unknown>;
  trace_blocks: TraceBlock[];
  attachments: AttachmentMetadata[];
  tool_execution?: ToolExecution | null;
  error?: string | null;
}