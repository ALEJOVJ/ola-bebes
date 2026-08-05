from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Modelos.tickets import tickets

class estados_ticketBase(SQLModel):
    nombre_e: str = Field(max_length=50)
    color: str = Field(max_length=20)

class estados_ticket(estados_ticketBase, table=True):
    __tablename__ = "estados_ticket" # ✅ Doble guion bajo
    id_estado: int | None = Field(default=None, primary_key=True)
    
    # ✅ Relación virtual: Un estado tiene muchos tickets
    tickets: list["tickets"] = Relationship(back_populates="estado")

class estados_ticketCrear(estados_ticketBase): pass
class estados_ticketEditar(estados_ticketBase): pass