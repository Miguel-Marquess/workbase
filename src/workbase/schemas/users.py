from sqlmodel import SQLModel, Field
from workbase.core.BaseModels.models import User, TimeStampModel
from workbase.core.schemas import PublicSchema


class TicketsPublic():
    pass

class UserCreate(User):
    ...
    password: str = Field(
        nullable=False,
        min_length=8
    )

class UserPublic(User, PublicSchema, TimeStampModel):
    tickets: list['TicketsPublic']

class UserUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=5)
    email: str | None = None
    password: str | None = Field(default=None, min_length=8)