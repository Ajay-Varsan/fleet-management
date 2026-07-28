from pydantic import BaseModel, EmailStr, ConfigDict
from app.models.user import RoleEnum

class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    role: RoleEnum = RoleEnum.FLEET_MANAGER

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    email: EmailStr
    full_name: str
    role: RoleEnum

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut
