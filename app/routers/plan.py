from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.plan import PlanRequest, PlanResponse
from app.services.plan_service import create_travel_plan
from app.services.user_auth_service import get_current_user


router = APIRouter(
    prefix="/plan",
    tags=["Plan"],
)


@router.post("", response_model=PlanResponse)
def create_plan(
    plan_data: PlanRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_travel_plan(plan_data.city, db)