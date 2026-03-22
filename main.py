from fastapi import FastAPI, File, UploadFile, Query, HTTPException
from fastapi.responses import JSONResponse
from PIL import Image
import io
import uuid
import time
from typing import Optional

app = FastAPI(
    title="Python Image Processing API",
    description="Image processing API built with Python (FastAPI + Pillow)",
    version="0.1.0"
)


class HealthResponse:
    def __init__(self, status: str, version: str):
        self.status = status
        self.version = version


class ProcessResponse:
    def __init__(self, success: bool, image_id: str, size_bytes: int, processing_time_ms: int):
        self.success = success
        self.image_id = image_id
        self.size_bytes = size_bytes
        self.processing_time_ms = processing_time_ms


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "0.1.0"
    }


@app.post("/api/v1/thumbnail")
async def generate_thumbnail(file: UploadFile = File(...)):
    """Generate thumbnail from uploaded image"""
    start = time.time()
    
    try:
        # Read image
        contents = await file.read()
        img = Image.open(io.BytesIO(contents))
        
        # Create thumbnail (200x200)
        img.thumbnail((200, 200), Image.Resampling.LANCZOS)
        
        # Save as JPEG
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG', quality=85)
        buffer.seek(0)
        
        processing_time = int((time.time() - start) * 1000)
        image_id = str(uuid.uuid4())
        
        return {
            "success": True,
            "image_id": image_id,
            "size_bytes": len(buffer.getvalue()),
            "processing_time_ms": processing_time
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image: {str(e)}")


@app.post("/api/v1/resize")
async def resize_image(
    file: UploadFile = File(...),
    width: int = Query(..., ge=1, le=4096),
    height: int = Query(..., ge=1, le=4096)
):
    """Resize image to specified dimensions"""
    start = time.time()
    
    try:
        # Read image
        contents = await file.read()
        img = Image.open(io.BytesIO(contents))
        
        # Resize image
        img = img.resize((width, height), Image.Resampling.LANCZOS)
        
        # Save as JPEG
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG', quality=85)
        buffer.seek(0)
        
        processing_time = int((time.time() - start) * 1000)
        image_id = str(uuid.uuid4())
        
        return {
            "success": True,
            "image_id": image_id,
            "size_bytes": len(buffer.getvalue()),
            "processing_time_ms": processing_time
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image: {str(e)}")


@app.post("/api/v1/convert")
async def convert_format(
    file: UploadFile = File(...),
    format: str = Query(default="PNG", regex="^(JPEG|PNG|WEBP|GIF)$")
):
    """Convert image to different format"""
    start = time.time()
    
    try:
        # Read image
        contents = await file.read()
        img = Image.open(io.BytesIO(contents))
        
        # Save in target format
        buffer = io.BytesIO()
        img.save(buffer, format=format, quality=85)
        buffer.seek(0)
        
        processing_time = int((time.time() - start) * 1000)
        image_id = str(uuid.uuid4())
        
        return {
            "success": True,
            "image_id": image_id,
            "size_bytes": len(buffer.getvalue()),
            "processing_time_ms": processing_time,
            "output_format": format
        }
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Invalid image: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
