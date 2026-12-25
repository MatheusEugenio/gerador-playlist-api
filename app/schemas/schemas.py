from uuid import UUID

from pydantic import BaseModel


class CommandRequest(BaseModel):
    text: str

class InterpretedCommand(BaseModel):
    artist: list[str]
    genre: list[str]
    qtd: int
    mood: str

class UserRequest(BaseModel):
    name: str
    email: str

class PlaylistRequestCreate(BaseModel):
    user_id: str
    input_type: str
    original_text: str
    interpreted_text: str
    preview_items: list[VideoPreview]
    status: str

class PlaylistResponse(BaseModel):
    title: str
    youtube_url: str | None = None
    status: str
    privacy: str

class VideoPreview(BaseModel):
    video_id: str
    title: str
    channel: str
    url: str

class PlaylistPreviewResponse(BaseModel):
    request_id: UUID
    status: str
    interpreted_request: InterpretedCommand
    videos: list[VideoPreview]

class PlaylistConfirmRequest(BaseModel):
    title: str
    privacy: str = "private"
    selected_video_ids: list[str] | None = None
