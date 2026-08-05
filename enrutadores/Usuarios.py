from Modelos.Usuarios import Usuario, UsuarioCrear, UsuarioEditar
from fastapi import APIRouter, status, HTTPException
from conexion_bd import Sesion_dependencia  # ✅ Corregido: era "conexion"
from sqlmodel import select

asis = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

@asis.get("/", response_model=list[Usuario])  # ✅ Quitado "/usuarios" duplicado
async def listar_usuarios(sesion: Sesion_dependencia):
    lista_usu = sesion.exec(select(Usuario)).all()
    return lista_usu

@asis.get("/{id_usuario}", response_model=Usuario)  # ✅ Quitado "/usuarios" duplicado
async def listar_usuario(id_usuario: int, mi_sesion: Sesion_dependencia):
    usuario = mi_sesion.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El usuario con ID {id_usuario} no existe"
        )
    return usuario

@asis.post("/", response_model=Usuario)  # ✅ Quitado "/usuarios" duplicado
async def crear_usuario(datos_usuario: UsuarioCrear, mi_sesion: Sesion_dependencia):
    nuevo_usuario = Usuario.model_validate(datos_usuario.model_dump())
    # ✅ Eliminada la línea: nuevo_usuario.id_rol = 1
    # El rol debe venir desde el frontend en datos_usuario
    mi_sesion.add(nuevo_usuario)
    mi_sesion.commit()
    mi_sesion.refresh(nuevo_usuario)
    return nuevo_usuario

@asis.patch("/{id_usuario}", response_model=Usuario)  # ✅ Quitado "/usuarios" duplicado
async def editar_usuario(id_usuario: int, datos_usuario: UsuarioEditar, mi_sesion: Sesion_dependencia):
    usuario = mi_sesion.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El usuario con ID {id_usuario} no existe"
        )
    usuario_dict = datos_usuario.model_dump(exclude_unset=True)
    usuario.sqlmodel_update(usuario_dict)
    mi_sesion.add(usuario)
    mi_sesion.commit()
    mi_sesion.refresh(usuario)
    return usuario

@asis.delete("/{id_usuario}", response_model=Usuario)  # ✅ Quitado "/usuarios" duplicado
async def eliminar_usuario(id_usuario: int, mi_sesion: Sesion_dependencia):
    usuario = mi_sesion.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El usuario con ID {id_usuario} no existe"
        )
    mi_sesion.delete(usuario)
    mi_sesion.commit()
    return usuario