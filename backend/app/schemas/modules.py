from typing import List, Literal

from pydantic import BaseModel, Field


ModuleInputMode = Literal["single_file", "multi_file", "chat_only"]
AcceptedFileType = Literal["pdf", "image", "doc", "text"]


class StarterPrompt(BaseModel):
    title: str = Field(..., description="Short starter prompt title shown in the UI")
    prompt: str = Field(..., description="Prompt text that can be preloaded into the workspace")


class ModuleCapability(BaseModel):
    title: str = Field(..., description="Capability label")
    description: str = Field(..., description="Short explanation of what the module can do")


class ModuleCard(BaseModel):
    key: str = Field(..., description="Unique module key")
    title: str = Field(..., description="Display title")
    subtitle: str = Field(..., description="Short subtitle")
    description: str = Field(..., description="Detailed module description")
    input_mode: ModuleInputMode = Field(..., description="Expected input style for the module")
    accepted_file_types: List[AcceptedFileType] = Field(
        default_factory=list,
        description="Supported upload file types for the module",
    )
    supports_follow_up_questions: bool = Field(
        True,
        description="Whether the module supports conversational follow-up questions",
    )
    supports_multi_file: bool = Field(
        False,
        description="Whether the module accepts multiple uploaded files",
    )
    starter_prompts: List[StarterPrompt] = Field(
        default_factory=list,
        description="Example prompts shown to users when the workspace opens",
    )
    capabilities: List[ModuleCapability] = Field(
        default_factory=list,
        description="Capability bullets shown in the module card or workspace",
    )


class ModuleCatalogResponse(BaseModel):
    success: bool = True
    modules: List[ModuleCard] = Field(default_factory=list)