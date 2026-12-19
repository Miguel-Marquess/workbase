from sqlmodel import SQLModel, Field
from datetime import datetime, timezone

def get_current_time():
    return datetime.now(timezone.utc)

class TimeStampModel(SQLModel):
    created_at: datetime = Field(
        default_factory=get_current_time,
        nullable=False
    )
    updated_at: datetime = Field(
        default_factory=get_current_time,
        nullable=False
    )

class User(SQLModel):
    name: str = Field(
            max_length=50,
            min_length=5,
            nullable=False,
            unique=True
        )
    email: str = Field(
        nullable=False,
        unique=True
    )