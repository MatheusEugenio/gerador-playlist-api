from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CommandRequest(BaseModel):
    text: str


class InterpretedCommand(BaseModel):
    artist: list[str]
    genre: list[str]
    qtd: int
    mood: str


class UserRequest(BaseModel):
    name: str = Field(max_length=100, min_length=3)
    email: str = Field(max_length=100, min_length=3)


class UserUpdateRequest(BaseModel):
    name: str | None = Field(default=None, max_length=100, min_length=3)
    email: str | None = Field(default=None, max_length=100, min_length=3)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str = Field(max_length=100, min_length=3)
    email: str = Field(max_length=100, min_length=3)
    created_at: datetime


class VideoPreview(BaseModel):
    video_id: str
    title: str
    channel: str
    url: str


class PlaylistRequestCreate(BaseModel):
    user_id: str
    input_type: str = Field(max_length=100, min_length=3)
    original_text: str
    interpreted_text: str
    preview_items: list[VideoPreview]
    status: str


class PlaylistResponse(BaseModel):
    id: UUID
    model_config = ConfigDict(from_attributes=True)

    title: str
    youtube_url: str | None = None
    status: str
    privacy: str


class PlaylistPreviewResponse(BaseModel):
    request_id: UUID
    status: str
    interpreted_request: InterpretedCommand
    videos: list[VideoPreview]


class PlaylistConfirmRequest(BaseModel):
    title: str
    privacy: str = "private"
    selected_video_ids: list[str] | None = None
