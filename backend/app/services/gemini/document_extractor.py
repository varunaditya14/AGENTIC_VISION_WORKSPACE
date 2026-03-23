from google.genai import types

from app.schemas.agent import AttachmentPayload
from app.services.gemini.client import (
    get_default_generation_config,
    get_default_model_name,
    get_gemini_client,
)


def run_gemini_document_prompt(
    *,
    prompt: str,
    attachment_payload: AttachmentPayload,
) -> tuple[str, str]:
    client = get_gemini_client()
    model_name = get_default_model_name()
    generation_config = get_default_generation_config()

    contents = [
        types.Part.from_bytes(
            data=attachment_payload.data,
            mime_type=attachment_payload.content_type,
        ),
        prompt,
    ]

    response = client.models.generate_content(
        model=model_name,
        config=generation_config,
        contents=contents,
    )

    response_text = getattr(response, "text", None) or ""
    return model_name, response_text