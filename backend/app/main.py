from fastapi import FastAPI, HTTPException
from .db import conectar
from .schemas import Lote, LoteNuevo
app = FastAPI(title = "API de lotes")

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de lotes"}

@app.get("/api/lotes", response_model=list[Lote])
def listar_lotes():
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("SELECT id, nombre_cultivo, area, descripcion_lote, cantidad_semilla FROM lote ORDER BY id")
        return cursor.fetchall()

@app.post("/api/lotes", response_model = Lote, status_code = 201)
def crear_lote(datos: LoteNuevo):

    nombre_cultivo = datos.nombre_cultivo.strip()
    if not nombre_cultivo:
        raise HTTPException(422, "Escribe un nombre de cultivo valido")
    
    area = datos.area.strip()
    if not area:
        raise HTTPException(422, "Escribe el area del cultivo en m²")

    descripcion_lote = datos.descripcion_lote.strip()
    if not descripcion_lote:
        raise HTTPException(422, "Escribe la descripcion del lote")

    cantidad_semilla = datos.cantidad_semilla
    if cantidad_semilla <= 0:
        raise HTTPException(422, "La cantidad de semilla debe ser mayor a 0")
    
    with conectar() as conexion, conexion.cursor() as  cursor:
        cursor.execute("INSERT INTO lote(nombre_cultivo, area, descripcion_lote, cantidad_semilla) VALUES (%s, %s, %s, %s)", (nombre_cultivo, area, descripcion_lote, cantidad_semilla))
        lote = Lote(id=cursor.lastrowid,nombre_cultivo = nombre_cultivo, area = area, descripcion_lote = descripcion_lote, cantidad_semilla = cantidad_semilla)
        conexion.commit()
        return lote
    

@app.delete("/api/lotes/{id}")
def eliminar_lote(id:int):
    with conectar() as conexion, conexion.cursor() as cursor:
        cursor.execute("DELETE FROM lote WHERE id = %s", (id,))
        if cursor.rowcount == 0:
            raise HTTPException(404, "Lote no encontrado")
        conexion.commit()
        return {"mensaje": "Lote eliminado"}