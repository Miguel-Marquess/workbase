import uuid
from datetime import datetime

from sqlalchemy import Column, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import Field, SQLModel

from workbase.core.base_models.mixins import ID, Auditor, TimeStampModel
from workbase.core.enums import Priority, Status


class User(SQLModel):
    name: str = Field(max_length=50, min_length=5, nullable=False, unique=True)
    email: str = Field(nullable=False, unique=True)
    is_active: bool = Field(default=True, nullable=False)


class TicketsMetadata:
    creator_id: uuid.UUID = Field(foreign_key='users.id')
    assigned_to_id: uuid.UUID | None = Field(default=None, foreign_key='users.id')
    closed_at: datetime | None = Field(default=None)

class Tickets(Auditor):
    title: str = Field(nullable=False, max_length=150)
    description: str = Field(sa_column=Column(Text))
    status: Status = Field(nullable=False, max_length=20, default=Status.OPEN)
    priority: Priority = Field(nullable=False, max_length=20, default=Priority.LOW)
    category_id: uuid.UUID = Field(
        foreign_key='categories.id'
    )

class Categories(SQLModel):
    name: str = Field(nullable=False, unique=True)
    description: str | None = Field(default=None, max_length=200)

class Comments(Auditor):
    ticket_id: uuid.UUID = Field(foreign_key='tickets.id', nullable=False)
    user_id: uuid.UUID = Field(foreign_key='users.id', nullable=False)
    content: str = Field(sa_column=Column(Text))


class TicketsHistory(TimeStampModel):
    ticket_id: uuid.UUID = Field(foreign_key='tickets.id')
    user_id: uuid.UUID = Field(foreign_key='users.id')
    changes: list[dict] = Field(sa_column=Column(JSONB, nullable=False))


class Files(TimeStampModel):
    ticket_id: uuid.UUID = Field(foreign_key='tickets.id')
    uploaded_by_id: uuid.UUID = Field(foreign_key='users.id')
    filename: str = Field(max_length=200, nullable=False)
    path: str = Field(nullable=False, max_length=200)
