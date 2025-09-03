from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import InscripcionCreate, InscripcionResponse
from app.database.database import get_db
from app.schemas.user import InscripcionCreate, InscripcionResponse
from app.models.user import Inscripcion as InscripcionModel

router = APIRouter(
    prefix="/inscripciones",
    tags=["inscripciones"]
)

@router.post("/", response_model=InscripcionResponse)
def create_inscripcion(inscripcion: InscripcionCreate, db: Session = Depends(get_db)):
    new_inscripcion = InscripcionModel(**inscripcion.dict())
    db.add(new_inscripcion)
    db.commit()
    db.refresh(new_inscripcion)
    return new_inscripcion

@router.get("/", response_model=list[InscripcionResponse])
def get_inscripciones(db: Session = Depends(get_db)):
    return db.query(InscripcionModel).all()