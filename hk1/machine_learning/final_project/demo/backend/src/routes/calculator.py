"""Step-by-step metric calculator: MaxSkew, NDKL, ABLE (no model needed)."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

import metrics

router = APIRouter(prefix="/api/metrics", tags=["metrics"])


class SeqBody(BaseModel):
    labels: list[str] = Field(min_length=1, description="group label of each ranked result, best first")
    k: int | None = None
    desired: dict[str, float] | None = None


class AbleBody(BaseModel):
    acc: float
    max_skew: float


@router.post("/maxskew")
def maxskew(body: SeqBody):
    try:
        return metrics.skew_report(body.labels, body.k or len(body.labels), body.desired)
    except ValueError as e:
        raise HTTPException(400, str(e))


@router.post("/ndkl")
def ndkl(body: SeqBody):
    try:
        return metrics.ndkl_report(body.labels, body.k or len(body.labels), body.desired)
    except ValueError as e:
        raise HTTPException(400, str(e))


@router.post("/able")
def able(body: AbleBody):
    try:
        return metrics.able_report(body.acc, body.max_skew)
    except ValueError as e:
        raise HTTPException(400, str(e))
