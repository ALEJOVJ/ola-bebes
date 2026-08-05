from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Modelos.Usuarios import Usuario # Importación para evitar ciclos

class RolBase(SQLModel):
    nombre_rol: str = Field(max_length=50)

class Rol(RolBase, table=True):
    __tablename__ = "rol"
    id_rol: int | None = Field(default=None, primary_key=True)
    
    # ✅ Relación virtual: Un rol tiene muchos usuarios
    usuarios: list["Usuario"] = Relationship(back_populates="rol")

class RolCrear(RolBase): pass
class RolEditar(RolBase): pass