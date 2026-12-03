import os
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent

MAX_UPLOAD_BYTES = 8 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp"
}

app = FastAPI(
    title="FaceLive AI",
    version="2.0.0",
    description="Real-time face transformation studio"
)

# Serve your original root-level frontend
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR)),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
async def home():
    index_file = BASE_DIR / "index.html"

    if not index_file.is_file():
        raise HTTPException(
            status_code=404,
            detail="index.html was not found."
        )

    return index_file.read_text(encoding="utf-8")


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "service": "FaceLive AI",
        "version": "2.0.0",
        "ai_engine": "not_configured"
    }


@app.get("/api/status")
async def ai_status():
    return {
        "website": "online",
        "camera_processing": "browser",
        "face_tracking": "not_configured",
        "ai_transformation": "not_configured",
        "gpu_inference": "not_connected"
    }


@app.post("/api/reference-image")
async def upload_reference_image(file: UploadFile = File(...)):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Upload a JPG, PNG or WebP image."
        )

    data = await file.read(MAX_UPLOAD_BYTES + 1)

    if not data:
        raise HTTPException(
            status_code=400,
            detail="The uploaded image is empty."
        )

    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Image must not exceed 8 MB."
        )

    # The image is validated but not saved.
    return {
        "ok": True,
        "filename": Path(file.filename or "reference-image").name,
        "bytes_received": len(data),
        "message": "Reference image validated successfully."
    }


@app.get("/api/ai-status")
async def ai_engine_status():
    return {
        "connected": False,
        "message": (
            "An authorized real-time AI inference "
            "provider must be configured."
        )
    }
