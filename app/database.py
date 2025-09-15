# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Engine sync (usamos SQLAlchemy sync + pymysql driver)
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    future=True,  # estilo 2.0
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)
Base = declarative_base()