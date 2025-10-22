# Windows Desktop App - Recherche & Empfehlungen

**Datum:** 2025-10-22
**Projekt:** Soccerberg AI Training Plan Optimizer
**Ziel:** Testprotokoll als Windows 10 Desktop App

---

## 1. Windows 10 Kompatibilität ✅

### Aktueller Status
Das Testprotokoll ist eine **Streamlit Python-Anwendung** und ist grundsätzlich **vollständig kompatibel** mit Windows 10.

**Tech Stack:**
- Python 3.13.7 (läuft auf Windows 10)
- Streamlit 1.31.0 (plattformübergreifend)
- Dependencies: google-genai, openai, python-dotenv, PyYAML

**Fazit:** ✅ Kann direkt auf Windows 10 gestartet werden mit:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 2. Desktop App Optionen

Es gibt **3 Hauptansätze**, um die Streamlit-App in eine Windows Desktop-Anwendung zu verwandeln:

### Option 1: PyInstaller + streamlit-desktop-app ⭐ EMPFOHLEN

**Was ist das?**
- Konvertiert Python-Code direkt in eine Windows .exe-Datei
- Nutzt `streamlit-desktop-app` Library mit PyWebView
- Kein Browser nötig - läuft als native Windows-App

**Vorteile:**
- ✅ Einfachste Implementierung
- ✅ Keine zusätzlichen Technologien (bleibt reine Python-Lösung)
- ✅ Kleinere Dateigröße (~50-150 MB)
- ✅ Ein-Klick-Installation für Endnutzer

**Nachteile:**
- ❌ Längere Startzeit bei "One-File"-Modus
- ❌ Kann bei komplexen Apps zu Problemen führen
- ❌ Benötigt .NET Framework 4.0+ und Edge WebView2 auf Windows

**Installation:**
```bash
pip install streamlit-desktop-app
```

**Erstellung der .exe:**
```bash
# Einfache Methode
streamlit-desktop-app --app app.py --name "Soccerberg Optimizer"

# Oder mit PyInstaller manuell:
pyinstaller --onefile --collect-all streamlit --copy-metadata streamlit app.py
```

**Empfehlung:** Nutze "One Directory" statt "One File" für schnellere Startzeiten.

---

### Option 2: Stlite + Electron 🚀 MODERN

**Was ist das?**
- Wandelt Streamlit in eine Electron Desktop-App um
- Nutzt Stlite (WebAssembly-Port von Streamlit)
- Läuft komplett offline ohne Python-Installation

**Vorteile:**
- ✅ Modernste Lösung
- ✅ Cross-Platform (Windows, Mac, Linux)
- ✅ Professionelles Look & Feel
- ✅ Einfache Auto-Update-Integration
- ✅ Kein Python auf Ziel-PC nötig

**Nachteile:**
- ❌ Größere Dateigröße (~150-300 MB)
- ❌ Komplexere Setup-Prozess (Node.js + Python)
- ❌ Manche Python-Libraries funktionieren nicht mit WASM

**Setup-Prozess:**

1. **package.json erstellen:**
```json
{
  "name": "soccerberg-optimizer",
  "version": "1.0.0",
  "main": "index.js",
  "scripts": {
    "app:dev": "stlite desktop serve app.py",
    "app:build": "stlite desktop build app.py ./build",
    "app:dist": "electron-builder"
  },
  "dependencies": {
    "@stlite/desktop": "latest",
    "electron": "latest"
  },
  "devDependencies": {
    "electron-builder": "latest"
  },
  "build": {
    "appId": "com.soccerberg.optimizer",
    "win": {
      "target": "nsis",
      "icon": "icon.ico"
    }
  }
}
```

2. **Dependencies installieren:**
```bash
npm install
```

3. **App bauen:**
```bash
npm run app:build
npm run app:dist
```

4. **Ergebnis:** `.exe` Installer in `./dist/` Ordner

---

### Option 3: PyInstaller + PyWebView (Hybrid)

**Was ist das?**
- PyInstaller packt Python-Code
- PyWebView erstellt ein natives Fenster
- Streamlit läuft im Hintergrund

**Vorteile:**
- ✅ Native Windows-Integration
- ✅ Kleinere Dateigröße als Electron

**Nachteile:**
- ❌ Komplexere Konfiguration
- ❌ Benötigt WebView2-Runtime

**Nicht empfohlen** - Option 1 ist einfacher, Option 2 ist moderner.

---

## 3. Update-Mechanismus

### Für PyInstaller-Apps: tufup ⭐

**Was ist tufup?**
- Modernste Auto-Update-Library für PyInstaller (2023+)
- Ersetzt veraltete Tools wie PyUpdater
- Funktioniert auf Windows, Linux, Mac

**Installation:**
```bash
pip install tufup
```

**Wie funktioniert es?**
1. App prüft beim Start auf Server nach neuer Version
2. Lädt Update im Hintergrund herunter
3. User wird benachrichtigt: "Update verfügbar"
4. Ein Klick auf "Update" installiert neue Version
5. App startet neu

**Implementierung:**
```python
from tufup.client import Client

# In app.py einfügen
def check_for_updates():
    client = Client(
        app_name='SoccerbergOptimizer',
        app_version='1.0.0',
        server_url='https://your-server.com/updates'
    )

    if client.check_for_updates():
        client.download_update()
        client.install_update()
```

---

### Für Electron-Apps: electron-updater ⭐

**Was ist electron-updater?**
- Standard-Lösung für Electron Auto-Updates
- Von Electron-Team gepflegt
- Unterstützt GitHub Releases, S3, Custom Server

**Installation:**
```bash
npm install electron-updater
```

**Wie funktioniert es?**
1. App prüft GitHub Releases (oder eigenen Server)
2. Lädt neue Version herunter (im Hintergrund)
3. User bekommt Notification
4. Update wird beim nächsten Start installiert

**Implementierung:**
```javascript
const { autoUpdater } = require('electron-updater');

autoUpdater.checkForUpdatesAndNotify();

autoUpdater.on('update-available', () => {
  console.log('Update verfügbar!');
});

autoUpdater.on('update-downloaded', () => {
  autoUpdater.quitAndInstall();
});
```

**Hosting-Optionen:**
- GitHub Releases (kostenlos)
- AWS S3
- DigitalOcean Spaces
- Eigener Server

---

## 4. Installation & Distribution

### PyInstaller-Variante

**Distribution:**
- ZIP-Datei mit Ordner → User entpackt und startet .exe
- NSIS Installer → Professionelles Setup-Programm
- Portable .exe → Ein-Klick-Start (langsam beim ersten Start)

**Empfehlung:** NSIS Installer mit Inno Setup:
```bash
pip install pyinstaller inno-setup
```

---

### Electron-Variante

**Distribution:**
- NSIS Installer (.exe) für Windows
- Automatisch erstellt mit `electron-builder`
- Installiert sich in `C:\Program Files\Soccerberg Optimizer`

**Setup in package.json:**
```json
"build": {
  "win": {
    "target": ["nsis"],
    "icon": "icon.ico"
  }
}
```

**Erstellt automatisch:**
- Setup.exe (Installer)
- Uninstaller
- Desktop-Verknüpfung
- Start-Menü-Eintrag

---

## 5. Empfehlung für Soccerberg Optimizer

### Kurzfristig (Schnellste Lösung): PyInstaller + streamlit-desktop-app

**Warum?**
- Schnell umsetzbar (1-2 Tage)
- Nutzt bestehenden Python-Code ohne Änderungen
- Einfach zu testen

**Nächste Schritte:**
1. `streamlit-desktop-app` installieren
2. App mit PyInstaller packen
3. Testen auf Windows 10
4. Installer mit Inno Setup erstellen
5. Verteilen als Download

**Geschätzte Größe:** 80-150 MB

---

### Langfristig (Professionellste Lösung): Electron + Stlite

**Warum?**
- Modernste Tech-Stack
- Bessere User Experience
- Einfachere Auto-Updates
- Cross-Platform (falls Mac/Linux später)

**Nächste Schritte:**
1. Stlite-Kompatibilität testen (alle Dependencies funktionieren?)
2. Electron-Setup erstellen
3. App mit electron-builder packen
4. Auto-Updates mit electron-updater einrichten
5. GitHub Releases für Updates nutzen

**Geschätzte Größe:** 150-250 MB

---

## 6. Vergleichstabelle

| Kriterium | PyInstaller | Electron + Stlite |
|-----------|-------------|-------------------|
| Entwicklungszeit | 1-2 Tage | 3-5 Tage |
| Dateigröße | 80-150 MB | 150-250 MB |
| Startzeit | 2-5 Sek | 1-2 Sek |
| Auto-Updates | Komplex (tufup) | Einfach (electron-updater) |
| Cross-Platform | Ja (neu bauen) | Ja (ein Build) |
| Python-Installation | In .exe enthalten | Nicht nötig (WASM) |
| Look & Feel | Basic | Modern |
| Offline-Fähig | Ja | Ja |

---

## 7. Konkrete nächste Schritte

### Quick-Win: PyInstaller-App in 2 Stunden erstellen

```bash
# 1. Streamlit-Desktop-App installieren
pip install streamlit-desktop-app

# 2. Requirements erweitern
echo "streamlit-desktop-app" >> requirements.txt

# 3. Build-Skript erstellen (build.py)
cat > build.py << 'EOF'
import PyInstaller.__main__

PyInstaller.__main__.run([
    'app.py',
    '--name=SoccerbergOptimizer',
    '--onedir',
    '--windowed',
    '--collect-all=streamlit',
    '--copy-metadata=streamlit',
    '--icon=icon.ico',
])
EOF

# 4. Bauen
python build.py

# 5. Testen
cd dist/SoccerbergOptimizer
./SoccerbergOptimizer.exe
```

**Ergebnis:** Funktionierender Ordner mit .exe in `dist/SoccerbergOptimizer/`

---

### Update-Flow (später hinzufügen)

**Mit tufup:**
1. Server aufsetzen (z.B. GitHub Releases)
2. `tufup` in App integrieren
3. Bei jedem Release: Neue Version hochladen
4. User öffnet App → "Update verfügbar" → Ein Klick → Fertig

---

## 8. Kosten & Hosting

### Für Updates hosten:

**GitHub Releases (KOSTENLOS):**
- Perfekt für PyInstaller + tufup
- Perfekt für Electron + electron-updater
- Bis zu 2 GB pro Release
- Unbegrenzte Downloads

**Eigener Server:**
- Nginx/Apache
- 5-10€/Monat (Hetzner, DigitalOcean)

---

## 9. Potenzielle Probleme & Lösungen

### Problem 1: App startet langsam (PyInstaller One-File)

**Lösung:**
- Nutze `--onedir` statt `--onefile`
- Erstelle Installer mit Inno Setup

### Problem 2: API-Keys in .exe sichtbar?

**Lösung:**
- User gibt eigene API-Keys ein (wie aktuell mit .env)
- Oder: Backend-API erstellen (Keys auf Server)

### Problem 3: Windows Defender blockiert .exe

**Lösung:**
- Code Signing Certificate kaufen (~300€/Jahr)
- Oder: Anleitung für User (Rechtsklick → "Trotzdem ausführen")

### Problem 4: Große Dateigröße

**Lösung:**
- PyInstaller: Nur notwendige Modules inkludieren
- Electron: Kompression aktivieren in electron-builder

---

## 10. Zusammenfassung

### Kann das Testprotokoll auf Windows 10 laufen?
✅ **JA** - Funktioniert bereits heute mit Python + Streamlit

### Kann man es als Desktop-App machen?
✅ **JA** - 3 verschiedene Optionen verfügbar

### Empfohlener Weg:
1. **Phase 1:** PyInstaller + streamlit-desktop-app (Quick Win)
2. **Phase 2:** Auto-Updates mit tufup hinzufügen
3. **Phase 3:** Langfristig zu Electron migrieren (optional)

### Kann man es downloaden und installieren?
✅ **JA** - Als .exe oder Installer

### Wie funktionieren Updates?
✅ **Automatisch** - Mit tufup (PyInstaller) oder electron-updater (Electron)

---

**Nächster Schritt:** Entscheidung treffen - PyInstaller oder Electron?

Für schnellen Start: **PyInstaller**
Für beste Qualität: **Electron**
