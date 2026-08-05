from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Modelos.tickets import tickets
    from Modelos.Usuarios import Usuario

class Asig_tecBase(SQLModel):
    fecha_asignacion: Optional[datetime] = Field(default_factory=datetime.now)
    id_ticket: int = Field(foreign_key="tickets.id_ticket")
    id_tecnico: int = Field(foreign_key="usuarios.id_usuario")

class asignacion_tecnico(Asig_tecBase, table=True):
    __tablename__ = "asignacion_tecnico"
    id_asignacion: int | None = Field(default=None, primary_key=True)
    
    # ✅ Relaciones virtuales
    ticket: Optional["tickets"] = Relationship()
    tecnico: Optional["Usuario"] = Relationship()

class Asig_tecCrear(Asig_tecBase): pass
class Asig_tecEditar(Asig_tecBase): pass