from sqlmodel import SQLModel, Field
from workbase.core.models import User, TimeStampModel
from workbase.core.schemas import PublicSchema

class UserCreate(User):
    ...
    password: str = Field(
        nullable=False
    )

class UserPublic(User, PublicSchema, TimeStampModel):
    is_active: bool

class UserUpdate(SQLModel):
    name: str | None = None
    email: str | None = None
    password: str | None = None