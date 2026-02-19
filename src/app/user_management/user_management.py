from fastapi.routing import APIRouter

from src.app.user_management import get_all_user, post_insert_user

user_management_router = APIRouter(prefix="/user_management")

user_management_router.include_router(get_all_user.router)
user_management_router.include_router(post_insert_user.router)
