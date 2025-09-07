# app/main.py
from fastapi import FastAPI, HTTPException
from app.Models.evento import EventoTrazabilidad
from app.Service.crud import guardar_evento_dynamodb

app = FastAPI()

@app.post("/eventos")
def registrar_evento(evento: EventoTrazabilidad):
    try:
        guardar_evento_dynamodb(evento)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"mensaje": "Evento recibido y guardado en DynamoDB"}
