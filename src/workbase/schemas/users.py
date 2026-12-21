from sqlmodel import SQLModel, Field
from workbase.core.models import User, TimeStampModel
from workbase.core.schemas import PublicSchema

class UserCreate(User):
    ...
    password: str = Field(
        nullable=False,
        min_length=8
    )

class UserPublic(User, PublicSchema, TimeStampModel):
    is_active: bool

class UserUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=5)
    email: str | None = None
    password: str | None = Field(default=None, min_length=8)