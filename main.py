from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models, schemas, crud
from database import SessionLocal, engine

# Esta línea crea las tablas físicamente en MySQL si aún no existen
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema Clínica Médica - UNACH")

# Dependencia para conectar/desconectar la BD en cada petición
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al Sistema de Gestión Clínica"}

# --- ENDPOINTS CRUD ---

@app.post("/pacientes/", response_model=schemas.Paciente)
def crear_paciente(paciente: schemas.PacienteCreate, db: Session = Depends(get_db)):
    return crud.crear_paciente(db=db, paciente=paciente)

@app.get("/pacientes/", response_model=List[schemas.Paciente])
def listar_pacientes(db: Session = Depends(get_db)):
    return crud.get_pacientes(db)

@app.post("/citas/", response_model=schemas.Cita)
def registrar_cita(cita: schemas.CitaCreate, db: Session = Depends(get_db)):
    return crud.crear_cita(db=db, cita=cita)