"""
File Manager - Speichert Konfigurationen und Results als YAML/JSON
"""

import json
import yaml
from pathlib import Path
from datetime import datetime
from typing import Dict


def ensure_output_dirs():
    """
    Stellt sicher dass outputs/results/ und outputs/configs/ existieren
    Erstellt Ordner falls nötig
    """
    Path("outputs/results").mkdir(parents=True, exist_ok=True)
    Path("outputs/configs").mkdir(parents=True, exist_ok=True)


def save_config_yaml(config: Dict) -> str:
    """
    Speichert Test-Konfiguration als YAML File

    Args:
        config: Dict mit allen Config-Parametern (profile, prompts, settings)

    Returns:
        Filename des gespeicherten Files

    Raises:
        PermissionError: Wenn Schreibrechte fehlen
        OSError: Bei anderen File I/O Fehlern
    """
    ensure_output_dirs()

    # Generiere Filename mit Timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"config_{timestamp}.yaml"
    filepath = Path("outputs/configs") / filename

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            yaml.dump(config, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

        return filename

    except PermissionError:
        raise PermissionError("Keine Schreibrechte für outputs/configs/. Prüfe Ordner-Permissions.")
    except OSError as e:
        if 'disk full' in str(e).lower() or 'no space' in str(e).lower():
            raise OSError("Festplatte voll. Gib Speicherplatz frei und versuche es erneut.")
        else:
            raise


def save_result_json(result: Dict) -> str:
    """
    Speichert Generierungs-Result als JSON File

    Args:
        result: Dict mit Result-Daten (content, duration, model, etc.)

    Returns:
        Filename des gespeicherten Files

    Raises:
        PermissionError: Wenn Schreibrechte fehlen
        OSError: Bei anderen File I/O Fehlern
    """
    ensure_output_dirs()

    # Generiere Filename mit Timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"plan_{timestamp}.json"
    filepath = Path("outputs/results") / filename

    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        return filename

    except PermissionError:
        raise PermissionError("Keine Schreibrechte für outputs/results/. Prüfe Ordner-Permissions.")
    except OSError as e:
        if 'disk full' in str(e).lower() or 'no space' in str(e).lower():
            raise OSError("Festplatte voll. Gib Speicherplatz frei und versuche es erneut.")
        else:
            raise


def load_yaml_file(filepath: str) -> Dict:
    """
    Lädt YAML File (z.B. Prompts oder Voice Examples)

    Args:
        filepath: Path zum YAML File

    Returns:
        Dict mit YAML-Inhalt

    Raises:
        FileNotFoundError: Wenn File nicht existiert
        yaml.YAMLError: Wenn YAML invalid ist
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def save_yaml_file(filepath: str, data: Dict):
    """
    Speichert Dict als YAML File

    Args:
        filepath: Path zum YAML File
        data: Dict mit Daten zum Speichern

    Raises:
        PermissionError: Wenn Schreibrechte fehlen
        OSError: Bei anderen File I/O Fehlern
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)
    except PermissionError:
        raise PermissionError(f"Keine Schreibrechte für {filepath}. Prüfe Ordner-Permissions.")
    except OSError as e:
        if 'disk full' in str(e).lower() or 'no space' in str(e).lower():
            raise OSError("Festplatte voll. Gib Speicherplatz frei und versuche es erneut.")
        else:
            raise


# =====================================================================
# CRUD OPERATIONS FOR CUSTOM DATA
# =====================================================================

CUSTOM_DATA_PATH = 'prompts/custom_data.yaml'


def load_custom_data() -> Dict:
    """
    Lädt custom_data.yaml mit allen benutzerdefinierten Items

    Returns:
        Dict mit custom_prompts, custom_profiles, custom_voice_outputs
    """
    try:
        return load_yaml_file(CUSTOM_DATA_PATH)
    except FileNotFoundError:
        # Erstelle leere Struktur falls File nicht existiert
        default_data = {
            'custom_prompts': {},
            'custom_profiles': {},
            'custom_voice_outputs': {}
        }
        save_yaml_file(CUSTOM_DATA_PATH, default_data)
        return default_data


def save_custom_data(data: Dict):
    """
    Speichert custom_data.yaml

    Args:
        data: Dict mit allen custom data
    """
    save_yaml_file(CUSTOM_DATA_PATH, data)


# Custom Prompts
def add_custom_prompt(key: str, name: str, prompt: str):
    """Fügt einen Custom Prompt hinzu"""
    data = load_custom_data()
    data['custom_prompts'][key] = {
        'name': name,
        'prompt': prompt
    }
    save_custom_data(data)


def delete_custom_prompt(key: str):
    """Löscht einen Custom Prompt"""
    data = load_custom_data()
    if key in data['custom_prompts']:
        del data['custom_prompts'][key]
        save_custom_data(data)


def update_custom_prompt(old_key: str, new_key: str, name: str, prompt: str):
    """Aktualisiert einen Custom Prompt"""
    data = load_custom_data()

    # Lösche alten Key falls Key geändert wurde
    if old_key != new_key and old_key in data['custom_prompts']:
        del data['custom_prompts'][old_key]

    # Speichere unter neuem/gleichem Key
    data['custom_prompts'][new_key] = {
        'name': name,
        'prompt': prompt
    }
    save_custom_data(data)


# Custom Profiles
def add_custom_profile(key: str, name: str, profile_data: Dict):
    """Fügt ein Custom Profile hinzu"""
    data = load_custom_data()
    data['custom_profiles'][key] = {
        'name': name,
        'data': profile_data
    }
    save_custom_data(data)


def delete_custom_profile(key: str):
    """Löscht ein Custom Profile"""
    data = load_custom_data()
    if key in data['custom_profiles']:
        del data['custom_profiles'][key]
        save_custom_data(data)


def update_custom_profile(old_key: str, new_key: str, name: str, profile_data: Dict):
    """Aktualisiert ein Custom Profile"""
    data = load_custom_data()

    # Lösche alten Key falls Key geändert wurde
    if old_key != new_key and old_key in data['custom_profiles']:
        del data['custom_profiles'][old_key]

    # Speichere unter neuem/gleichem Key
    data['custom_profiles'][new_key] = {
        'name': name,
        'data': profile_data
    }
    save_custom_data(data)


# Custom Voice Outputs
def add_custom_voice_output(key: str, name: str, json_text: str):
    """Fügt einen Custom Voice Output hinzu"""
    data = load_custom_data()
    data['custom_voice_outputs'][key] = {
        'name': name,
        'json': json_text
    }
    save_custom_data(data)


def delete_custom_voice_output(key: str):
    """Löscht einen Custom Voice Output"""
    data = load_custom_data()
    if key in data['custom_voice_outputs']:
        del data['custom_voice_outputs'][key]
        save_custom_data(data)


def update_custom_voice_output(old_key: str, new_key: str, name: str, json_text: str):
    """Aktualisiert einen Custom Voice Output"""
    data = load_custom_data()

    # Lösche alten Key falls Key geändert wurde
    if old_key != new_key and old_key in data['custom_voice_outputs']:
        del data['custom_voice_outputs'][old_key]

    # Speichere unter neuem/gleichem Key
    data['custom_voice_outputs'][new_key] = {
        'name': name,
        'json': json_text
    }
    save_custom_data(data)


# =====================================================================
# DELETE OPERATIONS FOR DEFAULT DATA
# =====================================================================

def delete_default_prompt(key: str):
    """Löscht einen Default System Prompt aus system_prompts.yaml"""
    prompts = load_yaml_file('prompts/system_prompts.yaml')
    if key in prompts:
        del prompts[key]
        save_yaml_file('prompts/system_prompts.yaml', prompts)


def delete_default_voice_output(key: str):
    """Löscht einen Default Voice Output aus voice_examples.yaml"""
    voices = load_yaml_file('prompts/voice_examples.yaml')
    if key in voices:
        del voices[key]
        save_yaml_file('prompts/voice_examples.yaml', voices)
