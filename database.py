from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "sqlite:///./users.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False} # connects to database
) # wire this is the wire that connects to the main fle

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # A temporary work area where you read/write things to the database.

Base = declarative_base() # used to define tables