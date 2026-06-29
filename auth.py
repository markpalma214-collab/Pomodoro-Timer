from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserCreate(BaseModel):
    user: str
    password: str

@app.post("/login")
async def register(user: UserCreate):
    return {
        "success": "User Successfully created!",
        "username": user.user
    }