import os
import uuid
import shutil
from fastapi import UploadFile
from app.config import settings
from app.utils.logger import logger

class StorageService:
    @staticmethod
    async def save_image(file: UploadFile) -> str:
        file_extension = os.path.splitext(file.filename)[1]
        image_id = str(uuid.uuid4())
        filename = f"{image_id}{file_extension}"
        file_path = os.path.join(settings.UPLOAD_DIR, filename)

        try:
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            logger.info(f"Image saved: {file_path}")
            return image_id
        except Exception as e:
            logger.error(f"Failed to save image: {e}")
            raise e

    @staticmethod
    def get_image_path(image_id: str) -> str | None:
        # Search for file with image_id and any extension
        for filename in os.listdir(settings.UPLOAD_DIR):
            if filename.startswith(image_id):
                return os.path.join(settings.UPLOAD_DIR, filename)
        return None
