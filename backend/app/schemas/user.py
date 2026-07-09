from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr


class UserSyncRequest(BaseModel):
    clerk_user_id: str
    email: EmailStr
    full_name: Optional[str] = None
    role: str = "analyst"


class UserSyncResponse(BaseModel):
    clerk_user_id: str
    email: EmailStr
    full_name: Optional[str] = None
    role: str
    status: str
