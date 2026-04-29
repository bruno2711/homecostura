from urllib.parse import quote_plus # Importe isso
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

usuario = "postgres"
senha = "@Soares27"
host = "localhost"
banco = "costura"

# O quote_plus transforma o '@' em '%40'
senha_formatada = quote_plus(senha)

SQLALCHEMY_DATABASE_URL = f"postgresql://{usuario}:{senha_formatada}@{host}:5432/{banco}"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

Base = declarative_base()

# 1. Certifique-se de ter o SessionLocal configurado
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()