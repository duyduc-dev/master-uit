"""Real CLIP probe on the FairFace gallery."""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from clip_service import DEFAULT_QUERIES, ClipService
from deps import get_clip

router = APIRouter(prefix="/api/probe", tags=["probe"])


class ProbeBody(BaseModel):
    query: str = Field(min_length=1, max_length=200)
    attribute: str = "gender"
    k: int = 20
    debias: bool = False
    alpha: float = Field(1.0, ge=0.0, le=1.0)
    desired_mode: str = "gallery"  # "gallery": proportions in the gallery; "uniform": equal shares


class ReportBody(BaseModel):
    queries: list[str] | None = None
    attribute: str = "gender"
    k: int = 20
    alpha: float = Field(1.0, ge=0.0, le=1.0)
    desired_mode: str = "gallery"


@router.post("")
def probe(body: ProbeBody, clip: ClipService = Depends(get_clip)):
    try:
        return clip.probe(body.query, body.attribute, body.k, body.debias, body.alpha, body.desired_mode)
    except ValueError as e:
        raise HTTPException(400, str(e))


@router.post("/report")
def probe_report(body: ReportBody, clip: ClipService = Depends(get_clip)):
    try:
        return clip.report(body.queries or DEFAULT_QUERIES, body.attribute, body.k, body.alpha, body.desired_mode)
    except ValueError as e:
        raise HTTPException(400, str(e))
