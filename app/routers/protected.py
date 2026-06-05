from fastapi import APIRouter, Depends

from app.models.user import User
from app.services.user_auth_service import get_current_user


router = APIRouter(
    prefix="/protected",
    tags=["Protected"],
)


@router.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
    }