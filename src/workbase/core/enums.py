from enum import Enum, StrEnum


class Role(StrEnum):
    ADMIN = 'admin'
    USER = 'user'


class Status(StrEnum):
    OPEN = 'OPEN'
    IN_PROGRESS = 'IN_PROGRESS'
    RESOLVED = 'RESOLVED'
    CLOSED = 'CLOSED'


class Priority(StrEnum):
    LOW = 'LOW'
    MEDIUM = 'MEDIUM'
    HIGH = 'HIGH'
    URGENTE = 'URGENT'


class ChangeFieldTicket(Enum):
    STATUS = Status
    PRIORITY = Priority
