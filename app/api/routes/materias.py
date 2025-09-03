from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from app.database.database import Base, get_db
from app.schemas.user import MateriaCreate, MateriaResponse
from app.schemas.user import MateriaResponse
from app.models.user import Materia as MateriaModel

router = APIRouter(
    prefix="/materias",
    tags=["materias"]
)

@router.post("/", response_model=MateriaResponse)
def create_materia(materia: MateriaCreate, db: Session = Depends(get_db)):
    new_materia = MateriaModel(**materia.dict())
    db.add(new_materia)
    db.commit()
    db.refresh(new_materia)
    return new_materia

@router.get("/", response_model=list[MateriaResponse])
def get_materias(db: Session = Depends(get_db)):
    return db.query(MateriaModel).all()