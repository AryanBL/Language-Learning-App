from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class VerifyRequest(BaseModel):
    token: str = Field(min_length=32, max_length=256)


class ResendRequest(BaseModel):
    email: EmailStr


class AccountResponse(BaseModel):
    id: UUID
    email: EmailStr
    role: str
    verified_at: datetime | None

    model_config = {"from_attributes": True}


class MessageResponse(BaseModel):
    message: str
