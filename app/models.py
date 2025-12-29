from datetime import datetime, timezone
from typing import Generic, TypeVar

from pydantic import BaseModel
from sqlmodel import Field, SQLModel

T = TypeVar('T')


class Campaign(SQLModel, table=True):
    campaign_id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    due_date: datetime = Field(default=None, index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc), index=True, nullable=True)


class CampaignCreate(BaseModel):
    name: str
    due_date: datetime


class Response(BaseModel, Generic[T]):
    data: T
