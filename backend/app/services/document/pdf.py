from pathlib import Path


async def read_uploaded_file_bytes(upload_file) -> bytes:
    file_bytes = await upload_file.read()
    await upload_file.seek(0)
    return file_bytes


def guess_mime_type_from_filename(filename: str) -> str:
    extension = Path(filename).suffix.lower()

    if extension == ".pdf":
        return "application/pdf"
    if extension == ".png":
        return "image/png"
    if extension in {".jpg", ".jpeg"}:
        return "image/jpeg"
    if extension == ".webp":
        return "image/webp"
    if extension == ".txt":
        return "text/plain"

    return "application/octet-stream"