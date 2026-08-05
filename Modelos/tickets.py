from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Modelos.estados_ticket import estados_ticket
    from Modelos.Usuarios import Usuario
    # (Puedes agregar Equipo y Ambiente si tienes sus modelos creados)

class TicketsBase(SQLModel):
    motivo: str
    fecha_salida: Optional[datetime] = None
    fecha_retorno: Optional[datetime] = None
    creado_en: Optional[datetime] = Field(default_factory=datetime.now)
    id_equipo: int = Field(foreign_key="equipos.id_equipo")
    id_ambiente: int = Field(foreign_key="ambientes.id_ambiente")
    creado_por: int = Field(foreign_key="usuarios.id_usuario")
    asignado_a: Optional[int] = Field(default=None, foreign_key="usuarios.id_usuario")
    id_estado: int = Field(foreign_key="estados_ticket.id_estado")
    id_motivo_no_reparacion: Optional[int] = Field(default=None, foreign_key="motivos_no_reparacion.id_motivo")

class tickets(TicketsBase, table=True):
    __tablename__ = "tickets"
    id_ticket: int | None = Field(default=None, primary_key=True) # ✅ Entero (SERIAL)
    
    # ✅ Relaciones virtuales
    estado: Optional["estados_ticket"] = Relationship(back_populates="tickets")
    creador: Optional["Usuario"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[tickets.creado_por]"}
    )
    tecnico_asignado: Optional["Usuario"] = Relationship(
        sa_relationship_kwargs={"foreign_keys": "[tickets.asignado_a]"}
    )

class TicketsCrear(TicketsBase): pass
class TicketsEditar(TicketsBase): pass