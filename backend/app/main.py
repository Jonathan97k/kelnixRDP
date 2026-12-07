from __future__ import annotations

import os
import shutil
import uuid
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

APP_NAME = os.getenv("APP_NAME", "Kelnix AI Clip Studio")
DATA_DIR = Path(os.getenv("DATA_DIR", "/data"))
UPLOAD_DIR = DATA_DIR / "uploads"
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "2048"))
ALLOWED_EXTENSIONS = {".mp4", ".mov", ".mkv", ".webm", ".m4v"}

app = FastAPI(title=APP_NAME, version="0.1.0")

origins = [x.strip() for x in os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.on_event("startup")
def prepare_storage() -> None:
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def root() -> dict:
    return {"name": APP_NAME, "status": "running", "docs": "/docs"}


@app.get("/health")
def health() -> dict:
    ffmpeg_available = shutil.which("ffmpeg") is not None
    return {"status": "ok" if ffmpeg_available else "degraded", "ffmpeg": ffmpeg_available}


@app.post("/api/v1/uploads")
async def upload_video(file: UploadFile = File(...)) -> dict:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail=f"Unsupported video extension: {suffix or 'none'}")

    media_id = str(uuid.uuid4())
    destination = UPLOAD_DIR / f"{media_id}{suffix}"
    max_bytes = MAX_UPLOAD_MB * 1024 * 1024
    total = 0

    try:
        with destination.open("wb") as output:
            while chunk := await file.read(1024 * 1024):
                total += len(chunk)
                if total > max_bytes:
                    output.close()
                    destination.unlink(missing_ok=True)
                    raise HTTPException(status_code=413, detail=f"File exceeds {MAX_UPLOAD_MB} MB limit")
                output.write(chunk)
    finally:
        await file.close()

    return {
        "media_id": media_id,
        "filename": file.filename,
        "size_bytes": total,
        "status": "uploaded",
        "message": "Upload received. Media inspection and AI processing are the next pipeline stages.",
    }
