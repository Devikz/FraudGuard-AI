from fastapi import APIRouter

from app.schemas.user import UserSyncRequest, UserSyncResponse

router = APIRouter()


@router.post("/sync-user", response_model=UserSyncResponse)
def sync_user(payload: UserSyncRequest) -> UserSyncResponse:
    # Clerk webhook/JWT verification can be added here when live Clerk keys are
    # configured. The MVP keeps this route explicit and side-effect-light.
    return UserSyncResponse(
        clerk_user_id=payload.clerk_user_id,
        email=payload.email,
        full_name=payload.full_name,
        role=payload.role,
        status="synced",
    )
