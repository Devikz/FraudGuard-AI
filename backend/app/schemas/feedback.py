from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AnalystActionRequest(BaseModel):
    analyst_id: Optional[str] = None
    notes: Optional[str] = None


class AnalystActionResponse(BaseModel):
    case_id: str
    action: str
    status: str
    notes: Optional[str] = None
    created_at: datetime
