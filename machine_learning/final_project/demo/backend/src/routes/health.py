from fastapi import APIRouter, Depends

from clip_service import DEFAULT_QUERIES, ClipService
from deps import get_clip

router = APIRouter(prefix="/api", tags=["system"])


@router.get("/health")
def health(clip: ClipService = Depends(get_clip)):
    return {"ok": True, **{k: v for k, v in clip.info().items() if k != "attributes"}}


@router.get("/gallery")
def gallery_info(clip: ClipService = Depends(get_clip)):
    return {**clip.info(), "default_queries": DEFAULT_QUERIES}
