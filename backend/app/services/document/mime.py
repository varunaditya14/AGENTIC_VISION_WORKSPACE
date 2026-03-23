from pathlib import Path

from fastapi import HTTPException, UploadFile, status

from app.schemas.agent import AttachmentMetadata, AttachmentPayload

ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/jpg",
    "image/webp",
    "text/plain",
}

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".txt",
}

MAX_FILE_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


async def build_attachment_payload(upload_file: UploadFile) -> AttachmentPayload:
    filename = upload_file.filename or "uploaded_file"
    content_type = upload_file.content_type or "application/octet-stream"
    extension = Path(filename).suffix.lower()

    if content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported content type: {content_type}",
        )

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported file extension: {extension}",
        )

    file_bytes = await upload_file.read()
    await upload_file.seek(0)

    size_bytes = len(file_bytes)
    if size_bytes > MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File too large: {filename}",
        )

    return AttachmentPayload(
        filename=filename,
        content_type=content_type,
        size_bytes=size_bytes,
        data=file_bytes,
    )


def payload_to_metadata(payload: AttachmentPayload) -> AttachmentMetadata:
    return AttachmentMetadata(
        filename=payload.filename,
        content_type=payload.content_type,
        size_bytes=payload.size_bytes,
    )