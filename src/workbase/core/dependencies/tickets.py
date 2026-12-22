from typing import Annotated

from pydantic import Field

from workbase.schemas.tickets import PriorityChange, StatusChange

TicketChange = Annotated[StatusChange | PriorityChange, Field(discriminator='field')]
