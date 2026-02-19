from fastapi.routing import APIRouter

from src.app.shared.models.userModel import User, UserModel
from src.app.shared.utils.dateUtils import DateUtils
from src.app.shared.utils.returnUtils import ResponseUtils
from src.app.user_management.services.user_management_service import (
    userManagementService as ums,
)

router = APIRouter()


@router.post(path="/insert_user", tags=["user management"])
async def insert_user(user: UserModel):
    try:
        if ums.get_user_by_username_and_email(user.username, user.email):
            return ResponseUtils.get_error_response(
                status_code=404, message="Username Or Email Existing"
            )

        datetime_now = DateUtils.getDateTimeNow()
        user_insert = User(
            username=user.username, email=user.email, created_at=datetime_now
        )
        ums.insert_user(user_insert)

        return {"message": "Insert Success"}
    except:
        raise
