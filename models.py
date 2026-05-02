from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Equipo(BaseModel):
    id: str
    nombre_completo: str
    media_name: str
    logo: Optional[str] = None
    color_primario: str
    color_secundario: Optional[str] = None
    descripcion: Optional[str] = None
    piloto1: Optional[str] = None
    piloto2: Optional[str] = None

class Categoria(BaseModel):
    id: str
    nombre: str
    descripcion: Optional[str] = None
    peso_minimo_kg: Optional[float] = None

class Piloto(BaseModel):
    id: str
    user_id: str # Referencia al User (si es que tienen cuenta de usuario)
    equipo_id: Optional[str] = None
    categoria_id: str
    numero_auto: int

class Pista(BaseModel):
    id: str
    nombre: str
    ubicacion: str
    longitud_km: float
    curvas: int

class Carrera(BaseModel):
    id: str
    pista_id: str
    categoria_id: str
    fecha: datetime
    estado: str # Programada, En Curso, Finalizada, Cancelada
    vueltas: int

class Tiempo(BaseModel):
    id: str
    carrera_id: str
    piloto_id: str
    vuelta: int
    tiempo_ms: int # Tiempo en milisegundos para mayor precisión

class Sancion(BaseModel):
    id: str
    carrera_id: str
    piloto_id: str
    motivo: str
    segundos_penalizacion: int

class Puntos(BaseModel):
    id: str
    carrera_id: str
    piloto_id: str
    puntos: float
    posicion: int
