from sqlmodel import SQLModel, Field

class Tickets(SQLModel, table=True):
    id: int | None = Field(nullable=False, primary_key=True)
    title: str | None = Field(nullable=False, max_length=150)