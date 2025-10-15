# ⚽ Soccerberg AI Training Plan Optimizer

Lokales Testing Tool zum Optimieren von AI Prompts für Fußball-Trainingspläne, bevor sie in Production deployed werden.

## 🎯 Zweck

Dieses Tool hilft Entwicklern, verschiedene AI Prompts und Modelle zu testen **ohne** ständig die Supabase Edge Function neu deployen zu müssen.

**Das Problem:** Jeder Test bedeutet Edge Function Update, Deployment, Warten → 5+ Minuten

**Die Lösung:** Lokale Streamlit App mit instant Feedback → 30 Sekunden pro Test

## ✨ Features

- **3-Spalten Interface:** Profile, Voice Input, System Prompt separat editierbar
- **Quick Load Presets:** Vordefinierte Profile und Voice Examples
- **Live Preview:** Sieht kombinierten Prompt in Echtzeit
- **Multi-Model Support:** Gemini 1.5 Pro/Flash + GPT-4o/Turbo
- **Model Comparison:** Teste 2-3 Models side-by-side
- **Editierbare Prompts:** Alle Prompts in `prompts/*.yaml` (kein Code-Edit nötig)
- **History:** Letzte 10 Tests mit Load-Funktion
- **Export:** Configs als YAML, Results als JSON

## 🚀 Quick Start

### 1. Setup

```bash
# In das Projekt-Verzeichnis wechseln
cd soccerberg-ai-optimizer

# Virtual Environment erstellen
python3 -m venv venv

# Virtual Environment aktivieren
source venv/bin/activate  # Mac/Linux
# oder
venv\Scripts\activate  # Windows

# Dependencies installieren
pip install -r requirements.txt
```

### 2. API Keys konfigurieren

Die `.env` Datei enthält bereits deinen Google Gemini API Key. Falls du auch OpenAI testen möchtest:

```bash
# .env öffnen und OpenAI Key hinzufügen
OPENAI_API_KEY=dein_openai_key_hier
```

**API Keys bekommen:**
- Google Gemini: https://makersuite.google.com/app/apikey
- OpenAI: https://platform.openai.com/api-keys

### 3. App starten

```bash
streamlit run app.py
```

Browser öffnet sich automatisch auf `http://localhost:8501`

## 📖 Nutzung

### Typischer Workflow

1. **Profile laden:** Wähle "Beginner Teen" aus Dropdown → Alle Felder füllen sich
2. **Voice Example laden:** Wähle "Detailliert" → Text Area füllt sich
3. **System Prompt wählen:** Wähle z.B. "V2: Detailed JSON"
4. **Preview checken:** Scrolle runter, sieh dir den kombinierten Prompt an
5. **Generate klicken:** Warte 2-4 Sekunden
6. **Result analysieren:** Ist der Plan gut? Zu lang? Zu technisch?
7. **Iterate:** Ändere System Prompt, Generate nochmal
8. **Save Winner:** Klicke "Save Configuration" für besten Prompt
9. **Deploy:** Kopiere System Prompt → Füge in Edge Function ein

### Prompts editieren

Alle Prompts sind in YAML-Dateien:

```bash
# Prompt Templates bearbeiten
open prompts/system_prompts.yaml

# Voice Examples bearbeiten
open prompts/voice_examples.yaml
```

Speichern → App neu laden (Strg+R im Browser) → Neue Prompts sind verfügbar!

### Model Comparison

1. Klicke "Compare 2 Models"
2. Wähle z.B. Gemini Pro + GPT-4o
3. Klicke "Run Comparison"
4. Warte ~5-8 Sekunden
5. Vergleiche Results side-by-side

Perfekt um herauszufinden: Ist Gemini wirklich besser als GPT-4o für Training Plans?

## 🏗️ Projekt-Struktur

```
soccerberg-ai-optimizer/
├── app.py                      # Hauptanwendung (736 Zeilen)
├── requirements.txt            # Python Dependencies
├── .env                        # API Keys (gitignored)
│
├── prompts/                   # EDITIERBARE Prompts
│   ├── system_prompts.yaml    # 4 System Prompt Templates
│   └── voice_examples.yaml    # 3 Voice Examples
│
├── src/
│   ├── agents/                # AI Model Wrapper
│   │   ├── base_agent.py
│   │   ├── gemini_agent.py
│   │   └── openai_agent.py
│   └── utils/                 # Helper Functions
│       ├── prompt_builder.py
│       └── file_manager.py
│
└── outputs/                   # Automatisch erstellt
    ├── results/              # Training Plans (JSON)
    └── configs/             # Gespeicherte Configs (YAML)
```

## 🎨 Screenshots / UI Layout

```
┌─────────────────────────────────────────────────────────────┐
│  ⚽ Soccerberg AI Training Plan Optimizer                   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                 │
│  │👤 Profile│  │🎤 Voice  │  │💬 Prompt │                 │
│  │          │  │          │  │          │                 │
│  │[Dropdown]│  │[Dropdown]│  │[Dropdown]│                 │
│  │          │  │          │  │          │                 │
│  │[Fields]  │  │[Text]    │  │[Text]    │                 │
│  │          │  │          │  │(groß)    │                 │
│  └──────────┘  └──────────┘  └──────────┘                 │
│                                                             │
│  ┌─────────────────────────────────────────────┐          │
│  │ 📝 Generated User Prompt (Preview)          │          │
│  │ [Kombinierter Prompt wird hier angezeigt]  │          │
│  └─────────────────────────────────────────────┘          │
│                                                             │
│  [🚀 Generate] [⚖️ Compare] [💾 Save Config]               │
│                                                             │
│  ┌─────────────────────────────────────────────┐          │
│  │ ✅ Generated in 2.34s                       │          │
│  │                                             │          │
│  │ 📋 Training Plan     │ 📊 Metadata          │          │
│  │ # Woche 1...        │ Duration: 2.34s      │          │
│  │ ...                 │ Tokens: 1247         │          │
│  └─────────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

## 🔧 Technische Details

- **Framework:** Streamlit (Python Web Framework)
- **AI APIs:** Google Gemini + OpenAI
- **Python Version:** 3.13.7
- **Datenbank:** Keine (alles lokal)
- **Deployment:** Keine (runs auf localhost)

## 💡 Tipps & Tricks

### Performance Testing

- **Gemini Flash** ist schneller und günstiger → Nutze für schnelle Tests
- **Gemini Pro** liefert bessere Qualität → Nutze für finale Prompts
- **GPT-4o** ist teuer → Nur für wichtige Vergleiche nutzen

### Prompt Optimization

1. **Start mit V1 Basic:** Einfacher Prompt, sieh dir Output-Struktur an
2. **Iterate zu V2 Detailed:** Mehr Struktur, bessere Details
3. **Test V3 Conversational:** Anderer Ton, mehr Empathie
4. **Custom Anpassungen:** Editiere den Gewinner in `prompts/system_prompts.yaml`

### Kosten sparen

- Nutze Gemini API (kostenlos bis 60 requests/minute)
- Teste nur notwendige Varianten
- Export Gewinner sofort → Nicht mehrfach regenerieren

## 🐛 Troubleshooting

### "API Keys fehlen!" Error

**Problem:** `.env` Datei nicht vorhanden oder Keys fehlen

**Lösung:**
```bash
cp .env.example .env
# Editiere .env und füge deine API Keys ein
```

### "ImportError: No module named streamlit"

**Problem:** Dependencies nicht installiert oder venv nicht aktiviert

**Lösung:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "YAML load error"

**Problem:** Syntax-Fehler in `prompts/*.yaml`

**Lösung:** Check YAML Syntax (Einrückung, Quotes). Online Validator: https://yamlchecker.com

### "Permission denied" beim Speichern

**Problem:** `outputs/` Ordner hat keine Schreibrechte

**Lösung:**
```bash
chmod +w outputs/
```

## 📚 Weiterführende Links

- [Streamlit Docs](https://docs.streamlit.io)
- [Google Gemini API](https://ai.google.dev/docs)
- [OpenAI API](https://platform.openai.com/docs)
- [YAML Syntax](https://yaml.org/spec/)

## 🤝 Für Soccerberg Team

### Relation zur Haupt-App

Dieses Tool ist **NICHT** Teil der Production App. Es ist ein separates Development Tool.

**Workflow:**
1. Entwickler testet Prompts hier (lokal, schnell)
2. Findet besten Prompt
3. Exported Config als YAML
4. Kopiert System Prompt in Supabase Edge Function
5. Deployed Edge Function
6. User bekommen bessere Pläne

### Nächste Schritte

Nach erfolgreichem Testing:

1. Öffne `outputs/configs/config_XXXXX.yaml`
2. Kopiere `system_prompt` Feld
3. Öffne Supabase Edge Function: `supabase/functions/generate-training-plan/index.ts`
4. Ersetze System Prompt
5. Deploye Edge Function: `supabase functions deploy generate-training-plan`

---

**Happy Prompt Optimizing! ⚽🤖**
