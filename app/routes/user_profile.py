from fastapi import APIRouter
from fastapi import Depends

from dependencies.auth import (
    get_current_user_id
)

from models.user_profile.user_profile_response import (
    UserProfileResponse
)

from services.user_profile_service import (
    UserProfileService
)

router = APIRouter(
    prefix="/api/drivehistory/user-profile",
    tags=["User Profile"]
)

@router.get(
    "",
    response_model=UserProfileResponse
)
def get_user_profile(
    user_id: str = Depends(
        get_current_user_id
    )
):
    username = (
        UserProfileService
        .get_username(user_id)
    )

    return UserProfileResponse(
        username=username
    )