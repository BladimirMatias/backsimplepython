from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User as UserModel   # SQLAlchemy
from app.schemas.user import UserCreate, UserResponse  # Pydantic
from app.api.controllers.user import get_users as get_users_controller, create_user as create_user_controller

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return get_users_controller(db)

@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return create_user_controller(db, user)
