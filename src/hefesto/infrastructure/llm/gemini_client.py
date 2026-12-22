from google import genai
from google.genai import types

from hefesto.core.config import Settings


class GeminiClient:
    def __init__(self, settings: Settings):
        self.client = genai.Client(api_key=settings.gemini_api_key.get_secret_value())
        self.model =settings.gemini_model
    
    def generate(self, prompt:str, response_schema):
        config = types.GenerateContentConfig(response_mime_type = "application/json", response_schema = response_schema )
        response= self.client.models.generate_content(model = self.model, contents=prompt, config=config)
            
        return response.parsed
