from sqlmodel import Field, SQLModel

from workbase.core.base_models.models import TimeStampModel, User
from workbase.core.schemas import PublicSchema
from workbase.schemas.tickets import TicketsPublic

class TicketsPublic(SQLModel):
    pass


class UserCreate(User):
    password: str = Field(nullable=False, min_length=8)


class UserPublic(User, PublicSchema, TimeStampModel):
    tickets: list[TicketsPublic]


class UserUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=5)
    email: str | None = None
    password: str | None = Field(default=None, min_length=8)
