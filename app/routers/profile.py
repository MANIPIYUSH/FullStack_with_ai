from fastapi import APIRouter, Depends

from dependencies.auth import get_current_user
from models.auth_user import AuthUser
from schemas.auth_schema import UserProfile

router = APIRouter()


@router.get("/profile", response_model=UserProfile)
def profile(current_user: AuthUser = Depends(get_current_user)):
    return current_user
