"""
Prompt Builder - Konstruiert den finalen User Prompt aus Profil + Voice Input
"""

from typing import Dict


def build_user_prompt(profile: Dict, voice_input: str, include_profile_data: bool) -> str:
    """
    Baut den finalen User Prompt basierend auf Profil-Daten und Voice Input

    Args:
        profile: Dict mit Profil-Feldern (age, position, experience, etc.)
        voice_input: Text vom Voice Agent (was User gesagt hat)
        include_profile_data: Ob Profil-Daten explizit eingefügt werden sollen

    Returns:
        Formatierter User Prompt String
    """

    if include_profile_data:
        # Variante 1: Mit SPIELER PROFIL Sektion
        prompt = "SPIELER PROFIL:\n"
        prompt += f"- Alter: {profile.get('age', '')} Jahre\n"
        prompt += f"- Position: {profile.get('position', '')}\n"
        prompt += f"- Erfahrung: {profile.get('experience', '')}\n"
        prompt += f"- Trainingszeit: {profile.get('time_per_week', '')}\n"
        prompt += f"- Ziele: {profile.get('goals', '')}\n"
        prompt += f"- Schwächen: {profile.get('weaknesses', '')}\n"
        prompt += "\n"
        prompt += "USER ANFRAGE:\n"
        prompt += voice_input if voice_input.strip() else "(Keine spezifische Anfrage)"
        prompt += "\n\n"
        prompt += "Erstelle einen personalisierten 1-Wochen Trainingsplan basierend auf diesen Informationen."

    else:
        # Variante 2: Nur Voice Input
        prompt = voice_input if voice_input.strip() else "Erstelle einen Trainingsplan."
        prompt += "\n\nErstelle einen Trainingsplan basierend auf diesen Informationen."

    return prompt


def format_profile_display(profile: Dict) -> str:
    """
    Formatiert Profil-Daten für Anzeige (z.B. in History)

    Args:
        profile: Dict mit Profil-Feldern

    Returns:
        Formatierter String für UI Anzeige
    """
    parts = []

    if profile.get('age'):
        parts.append(f"Alter {profile['age']}")

    if profile.get('position'):
        parts.append(profile['position'])

    if profile.get('experience'):
        parts.append(profile['experience'])

    return ", ".join(parts) if parts else "Kein Profil"
