from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models import user
from sqlalchemy import text
from app.api.routes import inscripciones, user
from app.api.routes import materias

"""comando para habilitar el scripts locales del windows 11 de mierda"""
#Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

"""correr el server"""
#uvicorn app.main:app --reload

# Crear la aplicación FastAPI
app = FastAPI(
    title="Sistema Educativo API",
    description="API para gestionar profesores, alumnos y materias",
    version="1.0.0",
)

# Ruta para probar la conexión a la base de datos
@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Verificar el estado de la aplicación y la base de datos."""
    try:
        # Intentar hacer una consulta simple
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "message": "La aplicación está funcionando correctamente",
        }
    except Exception as e:
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}
    
@app.get("/")
def read_root():
    return {
        "message": "Bienvenido a la API del Sistema Educativo",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health"
    }

app = FastAPI()

app.include_router(materias.router)
app.include_router(inscripciones.router)

app.include_router(materias.router)

app.include_router(user.router)