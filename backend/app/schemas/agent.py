from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


TraceKind = Literal[
    "thought_process",
    "tool_execution",
    "validation_logic",
    "execution_result",
    "structured_output",
]
TraceStatus = Literal["info", "success", "warning", "error"]
MessageRole = Literal["user", "assistant", "system"]


class ChatHistoryMessage(BaseModel):
    role: MessageRole
    content: str


class AttachmentMetadata(BaseModel):
    filename: str
    content_type: str
    size_bytes: Optional[int] = None


class AttachmentPayload(BaseModel):
    filename: str
    content_type: str
    size_bytes: int
    data: bytes


class TraceBlock(BaseModel):
    kind: TraceKind
    title: str
    content: str
    status: TraceStatus = "info"
    expanded_by_default: bool = False


class ToolExecution(BaseModel):
    code_label: str = "Executable Code (PYTHON)"
    code_text: str
    result_text: str


class AgentRequest(BaseModel):
    module_key: str = Field(..., min_length=1, description="Selected module key")
    prompt: str = Field(..., min_length=1, description="User prompt for the selected module")
    chat_history: List[ChatHistoryMessage] = Field(default_factory=list)


class AgentExecutionContext(BaseModel):
    module_key: str
    module_title: str
    module_subtitle: str
    prompt: str
    chat_history: List[ChatHistoryMessage] = Field(default_factory=list)
    chat_history_count: int = 0
    attachments: List[AttachmentMetadata] = Field(default_factory=list)
    attachment_payloads: List[AttachmentPayload] = Field(default_factory=list)
    attachment_count: int = 0


class AgentResponse(BaseModel):
    success: bool = True
    module_key: str
    module_title: str
    assistant_message: str
    structured_output: Dict[str, Any] = Field(default_factory=dict)
    trace_blocks: List[TraceBlock] = Field(default_factory=list)
    attachments: List[AttachmentMetadata] = Field(default_factory=list)
    tool_execution: Optional[ToolExecution] = None
    error: Optional[str] = None