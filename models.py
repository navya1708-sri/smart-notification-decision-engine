from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class NotificationEvent(BaseModel):
    user_id: str
    event_type: str
    message: str
    source: Optional[str] = None
    priority_hint: Optional[str] = None
    timestamp: datetime
    channel: Optional[str] = None
    dedupe_key: Optional[str] = None
    expires_at: Optional[datetime] = None


class DecisionResponse(BaseModel):
    decision: str
    reason: str
    evaluated_at: datetime