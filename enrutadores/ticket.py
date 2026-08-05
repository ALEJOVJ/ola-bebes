from fastapi import APIRouter, HTTPException, status
from Modelos.tickets import tickets, TicketsCrear, TicketsEditar
from conexion_bd import Sesion_dependencia
from sqlmodel import select

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.get("/", response_model=list[tickets])
async def listar_tickets(session: Sesion_dependencia):
    return session.exec(select(tickets)).all()

@router.get("/{id}", response_model=tickets)
async def listar_tickets_id(id: int, session: Sesion_dependencia): # ✅ Cambiado a int
    tik_bd = session.get(tickets, id)
    if not tik_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El Ticket con ID {id} no existe.")
    return tik_bd

@router.post("/", response_model=tickets)
async def crear_ticket(datos_tik: TicketsCrear, session: Sesion_dependencia):
    tik_validado = tickets.model_validate(datos_tik.model_dump())
    session.add(tik_validado)
    session.commit()
    session.refresh(tik_validado)
    return tik_validado

@router.patch("/{id}", response_model=tickets)
async def editar_ticket(id: int, datos_tik: TicketsEditar, session: Sesion_dependencia):
    tik_bd = session.get(tickets, id)
    if not tik_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El Ticket con ID {id} no existe.")
    tik_bd.sqlmodel_update(datos_tik.model_dump(exclude_unset=True))
    session.add(tik_bd)
    session.commit()
    session.refresh(tik_bd)
    return tik_bd

@router.delete("/{id}", response_model=tickets)
async def eliminar_ticket(id: int, session: Sesion_dependencia):
    tik_bd = session.get(tickets, id)
    if not tik_bd:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El Ticket con ID {id} no existe.")
    session.delete(tik_bd)
    session.commit()
    return tik_bd