"""
OpenAI Agent - Wrapper für OpenAI API (GPT-4o, GPT-4 Turbo)
"""

import time
from typing import Dict
from openai import OpenAI

from .base_agent import BaseAgent


class OpenAIAgent(BaseAgent):
    """
    Agent für OpenAI Models (GPT-4o, GPT-4 Turbo)
    """

    def __init__(self, model_name: str, api_key: str, temperature: float = 0.7, max_tokens: int = 2048):
        super().__init__(model_name, api_key, temperature, max_tokens)

        # Initialisiere OpenAI Client
        self.client = OpenAI(api_key=self.api_key)

    def generate(self, system_prompt: str, user_prompt: str) -> Dict:
        """
        Generiert Training Plan mit OpenAI API

        OpenAI nutzt Messages-Format mit separaten system/user roles
        """
        try:
            start_time = time.time()

            # API Call mit Chat Completion
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )

            duration = time.time() - start_time

            # Extrahiere Response
            content = response.choices[0].message.content

            # Token Usage
            tokens_used = None
            if response.usage:
                tokens_used = response.usage.total_tokens

            return {
                'content': content,
                'duration': duration,
                'model': self.model_name,
                'tokens_used': tokens_used,
                'error': None
            }

        except Exception as e:
            # Bei Fehler: Error Dict zurückgeben
            return {
                'content': '',
                'duration': 0.0,
                'model': self.model_name,
                'tokens_used': None,
                'error': f'OpenAI API Error: {str(e)}'
            }
