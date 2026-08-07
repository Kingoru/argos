import json

from core.ollama import OllamaClient
from core.utils import extract_json


class MemoryAnalyzer:

    def __init__(self):

        self.client = OllamaClient()

        self.model = "qwen3:8b"


    def analyze(self, message):

        prompt = f"""
Eres el analizador de memoria de un asistente personal.

Debes decidir si el siguiente mensaje merece guardarse como memoria permanente.

Guarda únicamente información útil para conversaciones futuras.

NO guardar:

- saludos
- despedidas
- emociones momentáneas
- clima
- preguntas
- respuestas temporales

Sí guardar:

- nombre
- edad
- empresa
- profesión
- tecnologías
- proyectos
- objetivos
- preferencias
- relaciones familiares

Tipos válidos:

profile
preference
fact
episode
none

Responde ÚNICAMENTE un JSON.

Ejemplo:

{{
    "save": true,
    "confidence": 0.99,
    "type": "profile",
    "key": "company",
    "value": "PixelRoot"
}}

Si no corresponde guardar:

{{
    "save": false
}}

Mensaje:

{message}
"""

        response = self.client.generate(

            model=self.model,

            prompt=prompt

        )

        return extract_json(

            response["response"]

        )