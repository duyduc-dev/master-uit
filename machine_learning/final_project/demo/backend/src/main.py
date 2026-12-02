"""FastAPI backend for the CLIP social-bias demo.

Run (from demo/backend):  uv run uvicorn main:app --app-dir src --reload --port 8000
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from clip_service import GALLERY, ClipService
from routes import routers


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.clip = ClipService()  # loads CLIP once and caches the gallery embeddings
    yield


app = FastAPI(title="CLIP social-bias demo", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
                   allow_methods=["*"], allow_headers=["*"])
app.mount("/gallery", StaticFiles(directory=GALLERY), name="gallery")
for r in routers:
    app.include_router(r)
