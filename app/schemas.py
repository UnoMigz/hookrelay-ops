from typing import Any

from pydantic import BaseModel, Field


class WebhookEvent(BaseModel):
    event_id: str = Field(min_length=1, max_length=100)
    event_type: str = Field(min_length=1, max_length=100)
    data: dict[str, Any]