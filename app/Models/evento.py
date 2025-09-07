# app/Models/evento.py
from pydantic import BaseModel
from typing import Optional, Dict, Any

class EventoTrazabilidad(BaseModel):
    producto_id: str
    tipo_evento: str
    fecha_evento: str
    descripcion_evento: str
    datos_evento: Optional[Dict[str, Any]] = None
