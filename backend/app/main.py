from fastapi import fastAPI, HTTException
from .db import conectar
from .schemas import Lote, loteNuevo
app = fastAPI(title = "API de lotes")

@app.get("/api/lotes", reponse_model=list[Lote])
def listar_lotes():
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("SELECT id, nombre_cultivo, area, descripcion_lote, cantidad_semilla FROM lote ORDER BY id")
        return cursor.fetchall()

@app.post("/api/lotes", reponse_model = Lote, status_code = 201)
def crear_lote(datos: loteNuevo):

    nombre_cultivo = datos.nombre_cultivo.strip()
    if not nombre_cultivo:
        raise HTTException(422, "Escribe un nombre de cultivo valido")
    
    area = datos.area.strip()
    if not area:
        raise HTTException(422, "Escribe el area del cultivo en m^2")

    descripcion_lote = datos.descripcion_lote.strip()
    if not descripcion_lote:
        raise HTTException(422, "Escribe la descripcion del lote")

    cantidad_semilla = datos.cantidad_semilla.strip()
    if not cantidad_semilla :
        raise HTTException(422, "Escribe la cantidad de semillas")
    
    with conectar() as conexion, conexion.cursor() as  cursor:
        cursor.execute("INSERT INTO lotes(nombre_cultivo) VALUES (%s)", (nombre_cultivo,))
        lote = Lote(id=cursor.lastrowid,nombre_cultivo = nombre_cultivo, area = area, descripcion_lote = descripcion_lote, cantidad_semilla = cantidad_semilla)
        conexion.commit()
        return lote

@app.delete("/api/tareas/{id}")
def eliminar_lote(id:int):
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("DELETE FROM lotes WHERE id = %s", (id))
        if cursor.rowcount == 0:
            raise HTTException(404, "Lote no encontrado")
        conexion.commit()
        return {"mensaje": "Lote eliminado"}