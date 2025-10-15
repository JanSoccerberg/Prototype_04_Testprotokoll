"""
Base Agent Class für AI Model Wrapper
Definiert die Schnittstelle die alle Agent-Implementierungen erfüllen müssen
"""

from abc import ABC, abstractmethod
from typing import Dict, Optional


class BaseAgent(ABC):
    """
    Abstract base class für AI Agents (Gemini, OpenAI, etc.)
    """

    def __init__(self, model_name: str, api_key: str, temperature: float = 0.7, max_tokens: int = 2048):
        """
        Initialisiert den Agent mit Basis-Konfiguration

        Args:
            model_name: Name des AI Models (z.B. "gemini-1.5-pro")
            api_key: API Key für den Service
            temperature: Kreativität des Models (0.0 - 1.0)
            max_tokens: Maximale Anzahl Tokens in der Response
        """
        self.model_name = model_name
        self.api_key = api_key
        self.temperature = temperature
        self.max_tokens = max_tokens

    @abstractmethod
    def generate(self, system_prompt: str, user_prompt: str) -> Dict:
        """
        Generiert eine AI Response basierend auf System + User Prompt

        Args:
            system_prompt: System-Anweisungen (z.B. "Du bist ein Fußballtrainer...")
            user_prompt: User Input (Spieler-Infos + Anfrage)

        Returns:
            Dict mit folgender Struktur:
            {
                'content': str,           # Generierter Text
                'duration': float,        # Zeit in Sekunden
                'model': str,            # Verwendetes Model
                'tokens_used': int|None, # Token Count (falls verfügbar)
                'error': str|None        # Fehlermeldung (falls fehlgeschlagen)
            }
        """
        pass
