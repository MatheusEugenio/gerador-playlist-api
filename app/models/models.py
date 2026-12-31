from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Enum as SQLAlchemyEnum, ForeignKey, JSON, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class PlaylistRequestStatus(str, Enum):
    RECEBIDA = "recebida"
    AGUARDANDO_CONFIRMACAO = "aguardando_confirmacao"
    CONCLUIDA = "concluida"
    FALHOU = "falhou"


class PlaylistStatus(str, Enum):
    PENDENTE = "pendente"
    CRIANDO = "criando"
    CONCLUIDA = "concluida"
    PARCIALMENTE_CONCLUIDA = "parcialmente_concluida"
    FALHOU = "falhou"


class PlaylistItemStatus(str, Enum):
    PENDENTE = "pendente"
    ADICIONADO = "adicionado"
    FALHOU = "falhou"


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(
        primary_key=True, default=uuid4
    )

    name: Mapped[str] = mapped_column(
        String(100)
    )

    email: Mapped[str] = mapped_column(
        String(100), unique=True
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False, precision=0),
        server_default=func.date_trunc("second", func.now())
    )

    oauth_accounts: Mapped[list["OAuthAccount"]] = relationship(
        back_populates="user"
    )

    playlist_requests: Mapped[list["PlaylistRequest"]] = relationship(
        back_populates="user"
    )


class OAuthAccount(Base):
    __tablename__ = "oauth_accounts"
    __table_args__ = (UniqueConstraint("provider", "provider_user_id"),)

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id")
    )

    provider: Mapped[str] = mapped_column(
        String(50)
    )

    provider_user_id: Mapped[str] = mapped_column(
        String(255)
    )

    encrypted_refresh_token: Mapped[str] = mapped_column(
        Text
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False, precision=0),
        server_default=func.date_trunc("second", func.now())
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    user: Mapped["User"] = relationship(
        back_populates="oauth_accounts"
    )


class PlaylistRequest(Base):
    __tablename__ = "playlist_requests"

    id: Mapped[UUID] = mapped_column(
        primary_key=True, default=uuid4
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id")
    )

    input_type: Mapped[str] = mapped_column(
        String(50)
    )

    original_text: Mapped[str] = mapped_column(
        Text
    )

    interpreted_text: Mapped[str | None] = mapped_column(
        Text
    )

    preview_items: Mapped[list[dict] | None] = mapped_column(
        JSON
    )

    status: Mapped[PlaylistRequestStatus] = mapped_column(
        SQLAlchemyEnum(
            PlaylistRequestStatus,
            name="playlist_request_status"
        ),
        default=PlaylistRequestStatus.RECEBIDA
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False, precision=0),
        server_default=func.date_trunc("second", func.now())
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    user: Mapped["User"] = relationship(
        back_populates="playlist_requests"
    )

    playlist: Mapped["Playlist | None"] = relationship(
        back_populates="request"
    )


class Playlist(Base):
    __tablename__ = "playlists"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    request_id: Mapped[UUID] = mapped_column(
        ForeignKey("playlist_requests.id"),
        unique=True
    )

    title: Mapped[str] = mapped_column(
        Text
    )

    youtube_playlist_id: Mapped[str | None] = mapped_column(
        String(255)
    )

    youtube_url: Mapped[str | None] = mapped_column(
        Text
    )

    privacy: Mapped[str] = mapped_column(
        String(50),
        default="private"
    )

    status: Mapped[PlaylistStatus] = mapped_column(
        SQLAlchemyEnum(
            PlaylistStatus,
            name="playlist_status",
            default=PlaylistStatus.PENDENTE
        )
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False, precision=0),
        server_default=func.date_trunc("second", func.now())
    )

    request: Mapped["PlaylistRequest"] = relationship(
        back_populates="playlist"
    )

    items: Mapped[list["PlaylistItem"]] = relationship(
        back_populates="playlist"
    )


class PlaylistItem(Base):
    __tablename__ = "playlist_items"

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    playlist_id: Mapped[UUID] = mapped_column(
        ForeignKey("playlists.id")
    )

    youtube_video_id: Mapped[str] = mapped_column(
        String(255)
    )

    youtube_playlist_item_id: Mapped[str | None] = mapped_column(
        String(255)
    )

    title: Mapped[str] = mapped_column(
        String(255)
    )

    channel_name: Mapped[str] = mapped_column(
        Text
    )

    position: Mapped[int]

    status: Mapped[PlaylistItemStatus] = mapped_column(
        SQLAlchemyEnum(
            PlaylistItemStatus,
            name="playlist_item_status",
        ),
        default=PlaylistItemStatus.PENDENTE
    )

    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False, precision=0),
        server_default=func.date_trunc("second", func.now())
    )

    playlist: Mapped["Playlist"] = relationship(
        back_populates="items"
    )
