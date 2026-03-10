from sqlalchemy.orm import Session
import models.models as models
import schemas.schemas as schemas

# --- Operaciones para Pacientes ---
def get_pacientes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Paciente).offset(skip).limit(limit).all()

def crear_paciente(db: Session, paciente: schemas.PacienteCreate):
    db_paciente = models.Paciente(
        nombre=paciente.nombre,
        edad=paciente.edad,
        tipo_sangre=paciente.tipo_sangre
    )
    db.add(db_paciente)
    db.commit()
    db.refresh(db_paciente)
    return db_paciente