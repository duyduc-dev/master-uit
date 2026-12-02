from fastapi import Request

from clip_service import ClipService


def get_clip(request: Request) -> ClipService:
    """The CLIP service is created once at startup and stored on app.state."""
    return request.app.state.clip
