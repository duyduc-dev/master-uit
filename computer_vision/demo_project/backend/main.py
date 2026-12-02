"""API of the demo. Run: uv run uvicorn main:app --reload"""
from contextlib import asynccontextmanager
from io import BytesIO

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

from classifier import Classifier
from steps import explain

MAX_BYTES = 10 * 1024 * 1024


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.classifier = Classifier()  # load once at startup
    yield


app = FastAPI(title="RepViT dog / cat / bird demo", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],  # React (Vite) dev server
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    classifier = app.state.classifier
    return {"status": "ok", "model": classifier.name, "device": classifier.device.type}


def read_image(file: UploadFile) -> Image.Image:
    data = file.file.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise HTTPException(413, "Image is larger than 10 MB")
    try:
        image = Image.open(BytesIO(data))
        image.load()
    except Exception:
        raise HTTPException(400, "File is not a readable image")
    return image


@app.post("/predict")
def predict(file: UploadFile = File(...)):
    return app.state.classifier.predict(read_image(file))


@app.post("/explain")
def explain_steps(file: UploadFile = File(...)):
    """The intermediate results of the four steps, for showing how the answer is made."""
    return explain(app.state.classifier, read_image(file))
