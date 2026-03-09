from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Esta es la dirección con tu IP de Windows para que WSL conecte
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:12345@192.168.208.1:3306/clinica_medica"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()