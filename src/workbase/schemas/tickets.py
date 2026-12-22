from typing import Literal
import uuid
from pydantic import BaseModel
from sqlmodel import SQLModel
from workbase.core.enums import Priority, Status
from workbase.core.base_models.models import (
    Tickets, TicketsMetadata, TimeStampModel
    )
from workbase.core.schemas import PublicSchema


class StatusChange(BaseModel):
    field: Literal['STATUS']
    old: Status | None
    new: Status


class PriorityChange(BaseModel):
    field: Literal['PRIORITY']
    old: Priority | None
    new: Priority

class TicketsCreate(Tickets):
    ...

class TicketsPublic(Tickets, PublicSchema, TicketsMetadata, TimeStampModel):
    ...

class TicketUpdate(SQLModel):
    title: str | None = None
    description: str | None = None
