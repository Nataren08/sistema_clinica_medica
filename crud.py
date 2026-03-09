from sqlalchemy.orm import Session
import models, schemas

# --- Operaciones para Pacientes ---
def get_pacientes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Paciente).offset(skip).limit(limit).all()

def crear_paciente(db: Session, paciente: schemas.PacienteCreate):
    db_paciente = models.Paciente(
        nombre=paciente.nombre,
        curp=paciente.curp,
        telefono=paciente.telefono
    )
    db.add(db_paciente)
    db.commit()
    db.refresh(db_paciente)
    return db_paciente

# --- Operaciones para Citas ---
def crear_cita(db: Session, cita: schemas.CitaCreate):
    db_cita = models.Cita(**cita.dict())
    db.add(db_cita)
    db.commit()
    db.refresh(db_cita)
    return db_cita

# --- Operaciones para Recetas ---
def crear_receta(db: Session, receta: schemas.RecetaCreate):
    db_receta = models.Receta(**receta.dict())
    db.add(db_receta)
    db.commit()
    db.refresh(db_receta)
    return db_receta