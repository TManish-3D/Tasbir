from pydantic import EmailStr,BaseModel,Field,ConfigDict
from typing import Literal
from datetime import datetime
import uuid

class UserBase(BaseModel):
    email:EmailStr
    username:str=Field(min_length=3)

class UserCreate(UserBase):
    password:str=Field(min_length=8)

class UserOut(UserBase):
    id:uuid.UUID
    role: Literal["normal_user", "gig_user"]
    is_active: bool
    created_at: datetime

    model_config=ConfigDict(from_attributes=True)


class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class TokenSchema(BaseModel):
    access_token: str
    token_type: str = "bearer"
    refresh_token:str

class RefreshRequest(BaseModel):
    refresh_token: str

class LogoutRequest(BaseModel):
    refresh_token: str