from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel
import edge_tts

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SolicitudVoz(BaseModel):
    texto: str
    voz: str = "es-ES-AlvaroNeural"

@app.post("/api/hablar")
async def generar_audio(datos: SolicitudVoz):
    comunicador = edge_tts.Communicate(datos.texto, datos.voz)
    audio_bytes = b""
    async for chunk in comunicador.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return Response(content=audio_bytes, media_type="audio/mpeg")
