import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv() # Loads variables from your .env file

# We'll use SQLite for development. It creates a 'kirana.db' file locally.
SQLALCHEMY_DATABASE_URL = "sqlite:///./kirana.db"

# The 'engine' is the actual connection to the database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 'SessionLocal' is what we'll use in our routes to talk to the DB
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All our models will inherit from this 'Base'
Base = declarative_base()

# This is a 'Dependency'—it opens a connection for a request and closes it after
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()