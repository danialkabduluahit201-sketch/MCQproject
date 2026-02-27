from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DB_URL = "postgresql://postgres:200888@localhost:5432/MCQproject"
engine = create_engine(DB_URL)
session_local = sessionmaker(bind=engine,autoflush=False,autocommit=False)
Base = declarative_base()