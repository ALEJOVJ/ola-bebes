from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from Modelos.roles import Rol

class UsuarioBase(SQLModel):
    nombre_u: str = Field(max_length=50)
    apellidos_u: str = Field(max_length=100)
    correo_u: str = Field(max_length=100, unique=True)
    contrasena_u: str = Field(max_length=255)
    tipo_documento: str = Field(max_length=20)
    numero_documento: str = Field(max_length=20, unique=True)
    telefono_u: Optional[str] = Field(default=None, max_length=20)
    creado_en: Optional[datetime] = Field(default_factory=datetime.now)
    id_rol: int = Field(foreign_key="rol.id_rol")

class Usuario(UsuarioBase, table=True):
    __tablename__ = "usuarios"
    id_usuario: int | None = Field(default=None, primary_key=True)
    
    # ✅ Relación virtual: Un usuario pertenece a un rol
    rol: Optional["Rol"] = Relationship(back_populates="usuarios")

class UsuarioCrear(UsuarioBase): pass
class UsuarioEditar(UsuarioBase): pass