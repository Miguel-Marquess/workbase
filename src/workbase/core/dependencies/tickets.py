from typing import Annotated
from workbase.schemas.tickets import StatusChange, PriorityChange
from pydantic import Field

TicketChange = Annotated[
    StatusChange | PriorityChange,
    Field(discriminator="field")
]