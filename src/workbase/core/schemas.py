from sqlmodel import SQLModel, Field
from pydantic import ConfigDict

import uuid

class PublicSchema(SQLModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID 