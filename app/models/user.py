from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base


class User(Base):
    __tablename__ = "usuarios"

    dni = Column(String, primary_key=True, index=True)
    nombre = Column(String(100))
    apellido = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    password = Column(String(255))
    is_profe = Column(String(10))  # Puedes usar Boolean si prefieres

    materias = relationship("Materia", back_populates="profesor")
    inscripciones = relationship("Inscripcion", back_populates="alumno")

class Materia(Base):
    __tablename__ = "materias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    profesor_id = Column(Integer, ForeignKey("usuarios.dni"))
    dia = Column(String(100))
    horario = Column(String(100))

    profesor = relationship("User", back_populates="materias")

User.materias = relationship("Materia", order_by=Materia.id, back_populates="profesor")

class Inscripcion(Base):
    __tablename__ = "inscripciones"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("usuarios.dni"))
    materia_id = Column(Integer, ForeignKey("materias.id"))

    alumno = relationship("User", back_populates="inscripciones")  # 👈 OK
