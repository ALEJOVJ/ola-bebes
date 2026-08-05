from Modelos.His_tickets import His_ticket, His_ticketCrear, His_ticketEditar
from fastapi import APIRouter, status, HTTPException
from conexion_bd import Sesion_dependencia  # ✅ Corregido: era "conexion"
from sqlmodel import select

asis = APIRouter(
    prefix="/his_tickets",
    tags=["Historial de Tickets"]
)

@asis.get("/", response_model=list[His_ticket])  # ✅ Quitado "/his_tickets" duplicado
async def listar_his_tickets(sesion: Sesion_dependencia):
    lista_his = sesion.exec(select(His_ticket)).all()
    return lista_his

@asis.get("/{id_historial}", response_model=His_ticket)  # ✅ Quitado "/his_tickets" duplicado
async def listar_his_ticket_id(id_historial: int, mi_sesion: Sesion_dependencia):
    his_ticket = mi_sesion.get(His_ticket, id_historial)
    if not his_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El historial de ticket con ID {id_historial} no existe"
        )
    return his_ticket

@asis.post("/", response_model=His_ticket)  # ✅ Quitado "/his_tickets" duplicado
async def crear_his_ticket(datos_his_ticket: His_ticketCrear, mi_sesion: Sesion_dependencia):
    nuevo_his_ticket = His_ticket.model_validate(datos_his_ticket.model_dump())
    mi_sesion.add(nuevo_his_ticket)
    mi_sesion.commit()
    mi_sesion.refresh(nuevo_his_ticket)
    return nuevo_his_ticket

@asis.patch("/{id_historial}", response_model=His_ticket)  # ✅ Quitado "/his_tickets" duplicado
async def editar_his_ticket(id_historial: int, datos_his_ticket: His_ticketEditar, mi_sesion: Sesion_dependencia):
    his_ticket = mi_sesion.get(His_ticket, id_historial)
    if not his_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El historial de ticket con ID {id_historial} no existe"
        )
    his_ticket_dict = datos_his_ticket.model_dump(exclude_unset=True)
    his_ticket.sqlmodel_update(his_ticket_dict)
    mi_sesion.add(his_ticket)
    mi_sesion.commit()
    mi_sesion.refresh(his_ticket)
    return his_ticket

@asis.delete("/{id_historial}", response_model=His_ticket)  # ✅ Quitado "/his_tickets" duplicado
async def eliminar_his_ticket(id_historial: int, mi_sesion: Sesion_dependencia):
    his_ticket = mi_sesion.get(His_ticket, id_historial)
    if not his_ticket:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # ✅ Cambiado de 400 a 404
            detail=f"El historial de ticket con ID {id_historial} no existe"
        )
    mi_sesion.delete(his_ticket)
    mi_sesion.commit()
    return his_ticket