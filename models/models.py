from sqlalchemy import Column, Integer, String
# Importamos Base desde donde lo tengas configurado (core o database)
from service.database import Base 

class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)  
    edad = Column(Integer, nullable=False)        
    tipo_sangre = Column(String(5), nullable=False) 