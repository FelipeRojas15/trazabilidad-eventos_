# app/Service/crud.py
import uuid
from datetime import datetime
from decimal import Decimal
from app.Database.dynamodb import table

def convertir_a_decimal(obj):
    if isinstance(obj, float):
        return Decimal(str(obj))
    elif isinstance(obj, dict):
        return {k: convertir_a_decimal(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convertir_a_decimal(v) for v in obj]
    else:
        return obj

def guardar_evento_dynamodb(evento):
    item = {
        'producto_id': evento.producto_id,
        'fecha_evento': evento.fecha_evento or datetime.utcnow().isoformat() + "Z",
        'evento_id': str(uuid.uuid4()),
        'tipo_evento': evento.tipo_evento,
        'descripcion_evento': evento.descripcion_evento,
    }
    if evento.datos_evento:
        item['datos_evento'] = convertir_a_decimal(evento.datos_evento)
    table.put_item(Item=item)
