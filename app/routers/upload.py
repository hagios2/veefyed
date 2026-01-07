from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from app.services.storage import StorageService
from app.dependencies import validate_api_key
from app.config import settings
from app.utils.logger import logger

router = APIRouter()

@router.post("/upload", dependencies=[Depends(validate_api_key)])
async def upload_image(file: UploadFile = File(...)):
    # Validate file type
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Invalid file type. Only JPEG and PNG are allowed.")
    
    # Check size by seeking to end for exact size (if file matches spooled file behavior)
    file.file.seek(0, 2)
    size = file.file.tell()
    file.file.seek(0)
    
    if size > settings.MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail=f"File size exceeds maximum limit of {settings.MAX_FILE_SIZE} bytes.")

    try:
        image_id = await StorageService.save_image(file)
        return {"image_id": image_id}
    except Exception as e:
        logger.error(f"Upload failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error during upload.")
