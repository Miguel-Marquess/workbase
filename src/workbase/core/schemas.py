import uuid

from pydantic import ConfigDict
from sqlmodel import SQLModel


class PublicSchema(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
