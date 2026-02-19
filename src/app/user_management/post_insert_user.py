from fastapi.routing import APIRouter

from src.app.user_management.services.user_management_service import (
    userManagementService,
)

router = APIRouter()


@router.get(path="/all_user", tags=["user management"])
async def all_user():
    try:
        books = userManagementService.get_all_user()
        if not books:
            return {"message": "Empty Data"}

        return books
    except:
        raise
