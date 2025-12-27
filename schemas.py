from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    user_type: str
    language: str
    font_size: int

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    user_type: str
    language: str
    font_size: int

    class Config:
        orm_mode = True
