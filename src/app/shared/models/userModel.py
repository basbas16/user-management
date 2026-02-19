from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr
from sqlmodel import Field, SQLModel


class UserModel(BaseModel):
    username: str = Field(max_length=50)
    email: EmailStr = Field(max_length=255)

    model_config = ConfigDict(extra="forbid")


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    username: str = Field(max_length=50)
    email: str = Field(max_length=255)
    created_at: Optional[datetime] = None
