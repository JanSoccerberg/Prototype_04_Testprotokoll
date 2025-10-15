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
