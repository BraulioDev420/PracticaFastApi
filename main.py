from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.responses import HTMLResponse

class Usuario(BaseModel):
    id: int | None = None
    name: str = Field(min_length=1)
    edad: int = Field(gt=0)

app = FastAPI()
users = []

next_id = 1

@app.post("/usuarios")
async def create_usuario(usuario: Usuario):
    global next_id
    usuario.id = next_id
    next_id += 1
    users.append(usuario)
    return usuario

@app.get("/usuarios")
async def list_usuarios():
    return users

@app.get("/usuarios/cantidad")
async def list_usuarios_cantidad():
    return {"Total usuarios en el sistema: " : len(users)}



@app.get("/usuarios/adultos")
async def list_usuarios_adultos():
    adultos = [u for u in users if u.edad >= 18]
    return adultos
    

@app.get("/usuarios/{usuario_id}")
async def list_usuarios_id(usuario_id: int):
    for u in users:
        if u.id == usuario_id:
            return u
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@app.delete("/usuarios/{usuario_id}")
async def delete_usuario(usuario_id: int):
    for u in users:
        if u.id == usuario_id:
            users.remove(u)
            return {"mensaje": f"Usuario con id {usuario_id} eliminado"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.put("/usuarios/{usuario_id}")
async def update_usuario(usuario_id : int, datos : Usuario):
    for u in users:
        if u.id == usuario_id:
            u.name = datos.name
            u.edad = datos.edad
            return u
    raise HTTPException(status_code=404, detail="Usuario no encontrado")
