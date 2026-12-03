import os
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

# Project directories
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

# Ensure static directory exists
STATIC_DIR.mkdir(parents=True, exist_ok=True)

# Upload configuration
MAX_UPLOAD_BYTES = 8 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp"
}

# Create FastAPI application
app = FastAPI(
    title="FaceLive AI",
    version="1.0.0",
    description="FaceLive AI web application API"
)

# Serve frontend files
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
async def home():
    index_file = STATIC_DIR / "index.html"

    if not index_file.is_file():
        raise HTTPException(
            status_code=503,
            detail="Frontend index.html is missing."
        )

    return index_file.read_text(encoding="utf-8")


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "service": "FaceLive AI",
        "ai_engine": "not_configured"
    }


@app.post("/api/reference-image")
async def upload_reference_image(
    file: UploadFile = File(...)
):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=415,
            detail="Upload a JPG, PNG, or WebP image."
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
            detail="Image must be smaller than 8 MB."
        )

    return {
        "ok": True,
        "filename": Path(file.filename or "image").name,
        "bytes_received": len(data),
        "message": (
            "Image validated successfully. "
            "An authorized AI inference provider "
            "is required for image transformation."
        )
    }


@app.get("/api")
async def api_info():
    return {
        "service": "FaceLive AI",
        "version": "1.0.0",
        "status": "running"
    }
