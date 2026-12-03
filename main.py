import os
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
MAX_UPLOAD_BYTES = 8 * 1024 * 1024
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}

app = FastAPI(title="FaceLive AI", version="1.0.0")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
async def home():
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "FaceLive AI", "ai_engine": "not_configured"}

@app.post("/api/reference-image")
async def upload_reference_image(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=415, detail="Upload a JPG, PNG, or WebP image.")
    data = await file.read()
    if not data or len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Image must be smaller than 8 MB.")
    # This starter validates the upload but does not persist personal face images.
    # A production AI provider integration should transmit images securely and
    # delete them according to a clearly disclosed retention policy.
    return {
        "ok": True,
        "filename": file.filename,
        "bytes_received": len(data),
        "message": "Image validated. Connect an authorized AI inference provider to transform frames."
    }
