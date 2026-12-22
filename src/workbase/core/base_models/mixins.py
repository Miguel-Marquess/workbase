from datetime import datetime, timezone
import uuid
from sqlmodel import Field, SQLModel

def get_current_time():
    return datetime.now(timezone.utc)

class ID:
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True
    )

class TimeStampModel(SQLModel):
    created_at: datetime = Field(
        default_factory=get_current_time,
        nullable=False
    )
    updated_at: datetime = Field(
        default_factory=get_current_time,
        nullable=False
    )

class Auditor(SQLModel):
    updated_by: uuid.UUID = Field(
        foreign_key='users.id'
    )

