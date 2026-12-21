from sqlmodel import SQLModel, Field
from workbase.core.enums import Role
from workbase.core.models import TimeStampModel, User
import uuid


class UserModel(User, TimeStampModel, table=True):
    __tablename__ = 'users'
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )
    role: Role = Field(
        max_length=20,
        nullable=False,
        default=Role.USER
    )
    password: str = Field(
        nullable=False,
        min_length=8
    )
    is_active: bool = Field(
        default=True,
        nullable=False
    )
