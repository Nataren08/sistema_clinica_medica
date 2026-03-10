from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

# Esquemas para Recetas
class RecetaBase(BaseModel):
    medicamento: str
    dosis: str
    duracion: str

class RecetaCreate(RecetaBase):
    cita_id: int

class Receta(RecetaBase):
    id: int
    class Config:
        from_attributes = True

# Esquemas para Citas
class CitaBase(BaseModel):
    doctor_nombre: str
    fecha_consulta: datetime
    proxima_cita: Optional[datetime] = None

class CitaCreate(CitaBase):
    paciente_id: int

class Cita(CitaBase):
    id: int
    recetas: List[Receta] = []
    class Config:
        from_attributes = True

# Esquemas para Pacientes
class PacienteBase(BaseModel):
    nombre: str
    edad: int        
    tipo_sangre: str 

class PacienteCreate(PacienteBase):
    pass

class Paciente(PacienteBase):
    id: int

    class Config:
        from_attributes = True