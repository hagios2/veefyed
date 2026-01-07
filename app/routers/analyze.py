from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.services.analysis import AnalysisService
from app.services.storage import StorageService
from app.dependencies import validate_api_key

router = APIRouter()

class AnalysisRequest(BaseModel):
    image_id: str

@router.post("/analyze", dependencies=[Depends(validate_api_key)])
async def analyze_image(request: AnalysisRequest):
    # Check if image exists
    path = StorageService.get_image_path(request.image_id)
    if not path:
        raise HTTPException(status_code=404, detail="Image not found")

    result = AnalysisService.analyze_image(request.image_id)
    return result
