"""
WheelTrack AIIMS — FastAPI Backend
AI-Powered Hospital Wheelchair Management System
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="WheelTrack AIIMS",
    description="AI-Powered Hospital Wheelchair Management System — AIIMS Delhi",
    version="0.1.0",
)

# Allow frontend dev server to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "service": "WheelTrack AIIMS",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
async def health():
    return {"status": "healthy"}
