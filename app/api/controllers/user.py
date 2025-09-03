from fastapi import APIRouter, Depends
from app.schemas.user import User
from app.schemas.user import UserCreate
from app.database.database import get_db
from sqlalchemy.orm import Session
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Usuarios"])

def get_users(db: Session):
    users = db.query(User).all()
    return users

def create_user(db: Session, user: UserCreate):
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def create_user_endpoint(user: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, user)

def get_users_endpoint(db: Session = Depends(get_db)):
    return get_users(db)
