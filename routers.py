from fastapi import APIRouter, HTTPException
from typing import List
from models import Equipo, Categoria, Piloto, Pista, Carrera, Tiempo, Sancion, Puntos

router = APIRouter()

# Mock Databases
equipos_db = []
categorias_db = []
pilotos_db = []
pistas_db = []
carreras_db = []
tiempos_db = []
sanciones_db = []
puntos_db = []

# --- Equipos ---
@router.get("/equipos", response_model=List[Equipo])
async def get_equipos():
    return equipos_db

@router.post("/equipos")
async def create_equipo(equipo: Equipo):
    equipos_db.append(equipo.dict())
    return {"status": "success", "message": "Equipo creado"}

@router.delete("/equipos/{equipo_id}")
async def delete_equipo(equipo_id: str):
    global equipos_db
    equipos_db = [e for e in equipos_db if e["id"] != equipo_id]
    return {"status": "success", "message": "Equipo eliminado"}

# --- Categorias ---
@router.get("/categorias", response_model=List[Categoria])
async def get_categorias():
    return categorias_db

@router.post("/categorias")
async def create_categoria(categoria: Categoria):
    categorias_db.append(categoria.dict())
    return {"status": "success", "message": "Categoría creada"}

# --- Pilotos ---
@router.get("/pilotos", response_model=List[Piloto])
async def get_pilotos():
    return pilotos_db

@router.post("/pilotos")
async def create_piloto(piloto: Piloto):
    pilotos_db.append(piloto.dict())
    return {"status": "success", "message": "Piloto creado"}

# --- Pistas ---
@router.get("/pistas", response_model=List[Pista])
async def get_pistas():
    return pistas_db

@router.post("/pistas")
async def create_pista(pista: Pista):
    pistas_db.append(pista.dict())
    return {"status": "success", "message": "Pista creada"}

# --- Carreras ---
@router.get("/carreras", response_model=List[Carrera])
async def get_carreras():
    return carreras_db

@router.post("/carreras")
async def create_carrera(carrera: Carrera):
    carreras_db.append(carrera.dict())
    return {"status": "success", "message": "Carrera creada"}

# --- Tiempos ---
@router.get("/tiempos", response_model=List[Tiempo])
async def get_tiempos():
    return tiempos_db

@router.post("/tiempos")
async def create_tiempo(tiempo: Tiempo):
    tiempos_db.append(tiempo.dict())
    return {"status": "success", "message": "Tiempo registrado"}

# --- Sanciones ---
@router.get("/sanciones", response_model=List[Sancion])
async def get_sanciones():
    return sanciones_db

@router.post("/sanciones")
async def create_sancion(sancion: Sancion):
    sanciones_db.append(sancion.dict())
    return {"status": "success", "message": "Sanción registrada"}

# --- Puntos ---
@router.get("/puntos", response_model=List[Puntos])
async def get_puntos():
    return puntos_db

@router.post("/puntos")
async def create_puntos(puntos: Puntos):
    puntos_db.append(puntos.dict())
    return {"status": "success", "message": "Puntos registrados"}
