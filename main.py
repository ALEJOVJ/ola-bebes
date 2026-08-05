from fastapi import FastAPI
from conexion_bd import lifespan
from enrutadores import roles, asig_tec, ticket, estados_ticket, His_tickets, Usuarios

app = FastAPI(lifespan=lifespan)

@app.get("/")
def prueba():
    return {"mensaje": "Servidor ASIS conectado correctamente"}

# Registrar todos los routers
app.include_router(roles.router)
app.include_router(asig_tec.router)
app.include_router(ticket.router)
app.include_router(estados_ticket.asis)
app.include_router(His_tickets.asis)
app.include_router(Usuarios.asis)