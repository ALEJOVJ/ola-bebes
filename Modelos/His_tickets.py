from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class His_ticketBase(SQLModel):
    accion: str = Field(max_length=100)
    observacion: Optional[str] = None
    fecha: Optional[datetime] = Field(default_factory=datetime.now)
    estado_resultante: Optional[str] = Field(default=None, max_length=50)
    id_ticket: int = Field(foreign_key="tickets.id_ticket")
    id_usuario: int = Field(foreign_key="usuarios.id_usuario")

class His_ticket(His_ticketBase, table=True):
    __tablename__ = "historial_tickets"
    id_historial: int | None = Field(default=None, primary_key=True)

class His_ticketCrear(His_ticketBase): pass
class His_ticketEditar(His_ticketBase): pass