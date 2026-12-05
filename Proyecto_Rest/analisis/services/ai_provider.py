
import json
from django.conf import settings

from google import genai
from google.genai import types


CHART_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "explanation": {
            "type": "STRING"
        },
        "charts": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "id": {"type": "STRING"},
                    "title": {"type": "STRING"},
                    "description": {"type": "STRING"},
                    "type": {
                        "type": "STRING",
                        "enum": [
                            "pie",
                            "donut",
                            "bar",
                            "horizontal_bar",
                            "line",
                            "stacked_bar",
                            "area",
                            "scatter"
                        ]
                    },
                    "dimension": {"type": "STRING"},
                    "metric": {
                        "type": "STRING",
                        "enum": ["count"]
                    }
                },
                "required": [
                    "id",
                    "title",
                    "description",
                    "type",
                    "dimension",
                    "metric"
                ]
            }
        }
    },
    "required": ["explanation", "charts"]
}


class GeminiProvider:

    def __init__(self):

        api_key = settings.GEMINI_API_KEY

        if not api_key:
            raise ValueError("GEMINI_API_KEY no configurada")

        self.client = genai.Client(api_key=api_key)

        self.model = settings.GEMINI_MODEL

    def generate_chart_plan(self, prompt, context):

        instructions = f"""
        Eres un especialista en análisis de datos
        y visualización empresarial para Tú LG3PL.

        Tu trabajo es interpretar solicitudes y proponer
        gráficos utilizando exclusivamente las dimensiones
        disponibles en los datos proporcionados.

        REGLAS:

        1. No inventes cantidades ni valores.
        2. No inventes dimensiones.
        3. Utiliza exclusivamente las dimensiones recibidas.
        4. Genera entre 1 y 5 gráficos relevantes.
        5. Utiliza únicamente la métrica count.
        6. No generes código de programación.
        7. Si la solicitud no puede resolverse con los datos,
           explica la limitación y devuelve charts vacío.
        8. Los identificadores deben ser únicos.

        DIMENSIONES DISPONIBLES:

        {json.dumps(context, ensure_ascii=False)}

        SOLICITUD DEL USUARIO:

        {prompt}
        """

        response = self.client.models.generate_content(
            model=self.model,
            contents=instructions,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_json_schema=CHART_SCHEMA,
                temperature=0.2,
            )
        )

        if not response.text:
            raise ValueError("Gemini devolvió una respuesta vacía")

        return json.loads(response.text)
