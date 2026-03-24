import uuid
import io
from PIL import Image
from fastapi import UploadFile
from app.config import get_settings

settings = get_settings()


def resize_avatar(file_bytes: bytes, max_size: int = 400) -> bytes:
    img = Image.open(io.BytesIO(file_bytes))
    img = img.convert("RGB")
    img.thumbnail((max_size, max_size))
    output = io.BytesIO()
    img.save(output, format="JPEG", quality=85)
    return output.getvalue()


async def upload_avatar(file: UploadFile, user_id: int) -> str:
    file_bytes = await file.read()
    resized = resize_avatar(file_bytes)
    filename = f"avatar_{user_id}_{uuid.uuid4().hex}.jpg"

    if settings.azure_storage_connection_string:
        from azure.storage.blob import BlobServiceClient
        client = BlobServiceClient.from_connection_string(settings.azure_storage_connection_string)
        blob = client.get_blob_client(container=settings.azure_storage_container, blob=filename)
        blob.upload_blob(resized, overwrite=True, content_settings={"content_type": "image/jpeg"})
        account_name = client.account_name
        return f"https://{account_name}.blob.core.windows.net/{settings.azure_storage_container}/{filename}"
    else:
        # Local fallback: save to /tmp
        import os
        os.makedirs("/tmp/avatars", exist_ok=True)
        path = f"/tmp/avatars/{filename}"
        with open(path, "wb") as f:
            f.write(resized)
        return f"/static/avatars/{filename}"
