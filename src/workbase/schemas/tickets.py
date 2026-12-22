from typing import Literal
from pydantic import BaseModel
from workbase.core.enums import Status, Priority

class StatusChange(BaseModel):
    field: Literal["STATUS"]
    old: Status | None
    new: Status


class PriorityChange(BaseModel):
    field: Literal["PRIORITY"]
    old: Priority | None
    new: Priority

