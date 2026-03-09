from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base

class Paciente(Base):
    __tablename__ = "pacientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False)
    curp = Column(String(18), unique=True, nullable=False)
    telefono = Column(String(15))
    citas = relationship("Cita", back_populates="paciente")

class Cita(Base):
    __tablename__ = "citas"
    id = Column(Integer, primary_key=True, index=True)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"))
    doctor_nombre = Column(String(150), nullable=False)
    fecha_consulta = Column(DateTime, nullable=False)
    proxima_cita = Column(DateTime)
    paciente = relationship("Paciente", back_populates="citas")
    recetas = relationship("Receta", back_populates="cita")

class Receta(Base):
    __tablename__ = "recetas"
    id = Column(Integer, primary_key=True, index=True)
    cita_id = Column(Integer, ForeignKey("citas.id"))
    medicamento = Column(String(200), nullable=False)
    dosis = Column(String(255), nullable=False)
    duracion = Column(String(100), nullable=False)
    cita = relationship("Cita", back_populates="recetas")