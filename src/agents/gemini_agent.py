"""
Google Gemini Agent - Wrapper für Gemini API
"""

import time
from typing import Dict
import google.generativeai as genai

from .base_agent import BaseAgent


class GeminiAgent(BaseAgent):
    """
    Agent für Google Gemini Models (1.5 Pro, 1.5 Flash)
    """

    def __init__(self, model_name: str, api_key: str, temperature: float = 0.7, max_tokens: int = 2048):
        super().__init__(model_name, api_key, temperature, max_tokens)

        # Konfiguriere Gemini API
        genai.configure(api_key=self.api_key)

        # Erstelle Model Instance
        self.model = genai.GenerativeModel(
            model_name=self.model_name,
            generation_config={
                'temperature': self.temperature,
                'max_output_tokens': self.max_tokens,
            }
        )

    def generate(self, system_prompt: str, user_prompt: str) -> Dict:
        """
        Generiert Training Plan mit Gemini API

        Gemini hat keine separate system_prompt message → kombiniere beide
        """
        try:
            start_time = time.time()

            # Kombiniere System + User Prompt
            # Gemini versteht "Du bist..." am Anfang als System-Anweisung
            combined_prompt = f"{system_prompt}\n\n{user_prompt}"

            # API Call
            response = self.model.generate_content(combined_prompt)

            duration = time.time() - start_time

            # Token Usage (falls verfügbar)
            tokens_used = None
            if hasattr(response, 'usage_metadata') and response.usage_metadata:
                tokens_used = response.usage_metadata.total_token_count

            return {
                'content': response.text,
                'duration': duration,
                'model': self.model_name,
                'tokens_used': tokens_used,
                'error': None
            }

        except Exception as e:
            # Bei Fehler: Error Dict zurückgeben (nicht crashen)
            return {
                'content': '',
                'duration': 0.0,
                'model': self.model_name,
                'tokens_used': None,
                'error': f'Gemini API Error: {str(e)}'
            }
