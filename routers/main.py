from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Importaciones de tus carpetas
import models.models as models
import schemas.schemas as schemas
import crud.crud as crud
from service.database import SessionLocal, engine

# ESTA LÍNEA ES LA QUE CREA LA TABLA EN MYSQL AUTOMÁTICAMENTE
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Clínica Médica - UNACH")

# Dependencia para la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al Sistema de Gestión Clínica"}

@app.post("/pacientes/", response_model=schemas.Paciente)
def crear_paciente(paciente: schemas.PacienteCreate, db: Session = Depends(get_db)):
    return crud.crear_paciente(db=db, paciente=paciente)

@app.get("/pacientes/", response_model=List[schemas.Paciente])
def listar_pacientes(db: Session = Depends(get_db)):
    return crud.get_pacientes(db)