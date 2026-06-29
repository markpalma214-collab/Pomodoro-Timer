from sqlalchemy import Column, String, Integer
from app.API_PROJECT.database import Base

class Users(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False) 
    password = Column(String, nullable=False)


class Users2(Base):
    __tablename__ = "blog_store"
    id = Column(Integer, primary_key=True, index=True)
    Caption = Column(String, nullable= False)
    Post = Column(String, nullable= False)
    username = Column(String, nullable=False)
    views = Column(Integer, default=0, nullable=False)

    



