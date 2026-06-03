from fastapi import APIRouter

from app.api.endpoints import user
from app.api.endpoints import role
from app.api.endpoints import post


api_router = APIRouter()


api_router.include_router(user.router)
api_router.include_router(role.router)
api_router.include_router(post.router)
