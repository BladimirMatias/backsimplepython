from pydantic import BaseModel


class User(BaseModel):
    name: str
    id: int
    # atributos


class LoginSchema(BaseModel):
    email: str
    password: str


class UserUpdate(User):
    password: str


class UserCreate(BaseModel):
    dni: str
    email: str
    password: str
    nombre: str
    apellido: str
    is_profe: str  # Puede ser "SI" o "NO"

class User(BaseModel):
    dni: int
    nombre: str
    apellido: str
    email: str
    password: str
    is_profe: str

    class Config:
        orm_mode = True

class UserResponse(BaseModel):
    dni: int
    nombre: str
    apellido: str
    email: str
    is_profe: str

    class Config:
        from_attributes = True   # 🔑 para que FastAPI convierta desde SQLAlchemy

class MateriaCreate(BaseModel):
    nombre: str
    profesor_id: str  # lo dejamos str para que coincida con dni del profesor
    dia: str
    horario: str

class MateriaResponse(BaseModel):
    id: int
    nombre: str
    profesor_id: str
    dia: str
    horario: str

    class Config:
        orm_mode = True

class InscripcionCreate(BaseModel):
    alumno_id: str   # coincide con usuarios.dni
    materia_id: int

class InscripcionResponse(BaseModel):
    id: int
    alumno_id: str
    materia_id: int

    class Config:
        orm_mode = True