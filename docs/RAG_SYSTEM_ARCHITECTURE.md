# RAG-System Architektur für Soccerberg AI Optimizer

## Übersicht

Dieses Dokument beschreibt die erweiterte Architektur mit RAG (Retrieval-Augmented Generation) für die intelligente Generierung von Fußball-Trainingsplänen.

---

## System-Komponenten

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE                           │
│  (Streamlit - Profile + Voice Input + Parameter)            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│               INPUT PROCESSING LAYER                         │
├─────────────────────────────────────────────────────────────┤
│  • Profile Validator (Pydantic)                             │
│  • Voice Input Parser (JSON Schema Validation)              │
│  • Context Analyzer (Detect: Recovery, Tapering, etc.)      │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                  RAG ORCHESTRATOR                            │
├─────────────────────────────────────────────────────────────┤
│  1. Query Builder                                            │
│     ├─ Metadata Filters (Position, Frequency, Focus, etc.)  │
│     └─ Embedding Generation (OpenAI text-embedding-3)       │
│                                                              │
│  2. Dual Retrieval                                           │
│     ├─ Training Plans DB → Top 3-5 Similar Plans           │
│     └─ Rules DB → Matching Rules (Triggers)                │
│                                                              │
│  3. Context Assembly                                         │
│     └─ Combine Retrieved Plans + Rules + Base Instructions │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              ENHANCED PROMPT BUILDER                         │
├─────────────────────────────────────────────────────────────┤
│  System Prompt =                                             │
│    • Base Instructions (Sportwissenschaftlich)              │
│    • + Retrieved Training Plans (as Examples)               │
│    • + Applicable Rules (Adjustments)                       │
│    • + User Profile & Voice Input                           │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    LLM GENERATION                            │
│          (Gemini 2.5 Flash / GPT-4o)                        │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              POST-PROCESSING & STORAGE                       │
├─────────────────────────────────────────────────────────────┤
│  • Quality Validation                                        │
│  • Save to Database (für zukünftige RAG)                    │
│  • User Feedback Collection                                 │
└─────────────────────────────────────────────────────────────┘
```

---

## Datenbank-Schema

### 1. Training Plans Vektor-DB

**Technologie-Optionen:**
- **Pinecone** (Managed, einfach zu skalieren)
- **Qdrant** (Open Source, lokal oder Cloud)
- **ChromaDB** (Leichtgewichtig, embedded)
- **Weaviate** (Hybrid Search)

**Schema:**

```python
{
    "id": "plan_001",
    "content": "# Stürmer Trainingsplan - 3x/Woche\n\n## Montag...",
    "embedding": [0.123, 0.456, ...],  # 1536 dimensions

    "metadata": {
        # Kategorisierung
        "position": "Stürmer",
        "training_frequency": 3,
        "sessions_per_week": 3,
        "minutes_per_session": 60,

        # Fokus-Bereiche (Multi-label)
        "focus_areas": [
            "Schusskraft",
            "Schnelligkeit",
            "Positionsspiel"
        ],

        # Spieler-Eigenschaften
        "age_min": 18,
        "age_max": 25,
        "experience_level": "advanced",  # beginner, intermediate, advanced, professional

        # Ressourcen
        "equipment_required": ["Gym", "Field", "Gewichte"],
        "location": ["Field", "Gym"],

        # Kontext
        "context": {
            "season_phase": "preparation",  # preparation, competition, transition
            "intensity_level": "high",       # low, medium, high
            "post_match_recovery": false,
            "pre_match_tapering": false,
            "injury_rehabilitation": false
        },

        # Qualitäts-Metriken
        "quality_score": 8.5,
        "expert_reviewed": true,
        "usage_count": 147,
        "avg_user_rating": 4.2,
        "success_rate": 0.87,

        # Metadaten
        "created_at": "2024-01-15T10:00:00Z",
        "updated_at": "2024-03-20T14:30:00Z",
        "author": "Sportwissenschaftler Dr. Schmidt",
        "source": "UEFA B-Lizenz Curriculum"
    }
}
```

### 2. Rules Database

**Schema:**

```python
{
    "id": "rule_001",
    "name": "Post-Match Recovery Protocol",
    "description": "Trainingsanpassung nach intensivem Wettkampf",
    "content": "Nach einem Match mit >80% Spielzeit und >85% durchschnittlicher Herzfrequenz...",
    "embedding": [0.234, 0.567, ...],

    "triggers": {
        # Bedingungen für Regel-Aktivierung
        "team_events": {
            "match_within_hours": 72,      # Innerhalb letzter 72h
            "match_intensity": ["high"],    # low, medium, high
            "playing_time_min": 60          # Mind. 60min Spielzeit
        },
        "fitness_feel": {
            "max": 5                        # Fitness-Gefühl ≤ 5
        },
        "stress_level": {
            "min": 6                        # Stress-Level ≥ 6
        },
        "sleep_hours": {
            "max": 6                        # Schlaf ≤ 6h
        },
        "injuries": {
            "has_active_injury": false      # Keine akute Verletzung
        }
    },

    "adjustments": {
        # Trainingsplan-Modifikationen
        "intensity_multiplier": 0.6,        # 40% Reduktion
        "volume_multiplier": 0.7,           # 30% Reduktion
        "duration_multiplier": 0.8,         # 20% kürzer

        "focus_shift": [
            "Regeneration",
            "Mobilität",
            "Stretching",
            "Low-Intensity Cardio"
        ],

        "avoid_exercises": [
            "Sprints",
            "Plyometrics",
            "High Impact Jumps",
            "Intensive Zweikämpfe"
        ],

        "recommended_exercises": [
            "Aqua Jogging",
            "Yoga",
            "Foam Rolling",
            "Light Jogging (60-70% HRmax)",
            "Stretching & Mobility Work"
        ],

        "rest_days_recommended": 1
    },

    "scientific_basis": {
        "principle": "Supercompensation & Recovery",
        "description": "Nach intensiver Belastung benötigt der Körper 48-72h für vollständige Regeneration...",
        "references": [
            "Smith et al. (2020): Post-Match Recovery in Elite Soccer",
            "UEFA Training Guidelines 2023",
            "Bompa & Haff (2009): Periodization Training"
        ]
    },

    "priority": 1,                          # 1 = highest priority
    "category": "recovery_management",
    "created_at": "2024-01-10T09:00:00Z"
}
```

### 3. User Profile & History Database (PostgreSQL)

**Schema:**

```sql
-- Spieler-Profile
CREATE TABLE player_profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),

    -- Basis-Daten
    age INTEGER CHECK (age >= 10 AND age <= 40),
    position VARCHAR(50),
    experience_level VARCHAR(20),

    -- Trainings-Präferenzen
    training_frequency INTEGER,
    minutes_per_session INTEGER,
    goals TEXT[],
    weaknesses TEXT[],

    -- Metadaten
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Trainingsplan-Historie
CREATE TABLE training_plan_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    profile_id UUID REFERENCES player_profiles(id),

    -- Plan-Daten
    plan_content TEXT,
    system_prompt TEXT,
    user_prompt TEXT,

    -- Kontext
    voice_input JSONB,
    applied_rules JSONB,
    retrieved_examples JSONB,

    -- Generation-Metadaten
    model_used VARCHAR(50),
    temperature FLOAT,
    tokens_used INTEGER,
    duration_seconds FLOAT,

    -- Qualitäts-Feedback
    user_rating INTEGER CHECK (user_rating >= 1 AND user_rating <= 5),
    user_feedback TEXT,
    was_used BOOLEAN DEFAULT false,

    created_at TIMESTAMP DEFAULT NOW()
);

-- Belastungs-Tracking
CREATE TABLE workload_tracking (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    profile_id UUID REFERENCES player_profiles(id),

    -- Training Session
    session_date DATE,
    session_type VARCHAR(50),  -- training, match, recovery
    duration_minutes INTEGER,
    intensity_level INTEGER CHECK (intensity_level >= 1 AND intensity_level <= 10),

    -- Biometrische Daten
    fitness_feel INTEGER CHECK (fitness_feel >= 1 AND fitness_feel <= 10),
    stress_level INTEGER CHECK (stress_level >= 1 AND stress_level <= 10),
    sleep_hours FLOAT,

    -- Kumulierte Belastung (Auto-berechnet)
    acute_workload FLOAT,      -- 7-Tage Durchschnitt
    chronic_workload FLOAT,    -- 28-Tage Durchschnitt
    acwr FLOAT,                -- Acute:Chronic Workload Ratio

    created_at TIMESTAMP DEFAULT NOW()
);

-- Verletzungs-Historie
CREATE TABLE injury_history (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    profile_id UUID REFERENCES player_profiles(id),

    injury_type VARCHAR(100),
    body_part VARCHAR(50),
    severity VARCHAR(20),      -- minor, moderate, severe

    occurred_date DATE,
    return_to_play_date DATE,
    days_out INTEGER,

    -- Rehabilitation
    rehab_protocol TEXT,
    is_fully_recovered BOOLEAN DEFAULT false,

    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## RAG Pipeline - Detaillierter Workflow

### Phase 1: Input Verarbeitung

```python
# src/rag/input_processor.py

from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime, timedelta

class PlayerProfile(BaseModel):
    age: int = Field(ge=10, le=40)
    position: str = Field(min_length=1)
    experience_level: str
    training_frequency: int = Field(ge=1, le=7)
    minutes_per_session: int = Field(ge=30, le=180)
    goals: List[str]
    weaknesses: List[str]

    @validator('position')
    def validate_position(cls, v):
        valid_positions = [
            'Stürmer', 'Mittelfeld', 'Verteidigung',
            'Torwart', 'Außenverteidiger', 'Sechser'
        ]
        if v not in valid_positions:
            raise ValueError(f'Position muss eine von {valid_positions} sein')
        return v

class VoiceInput(BaseModel):
    fitness_feel: int = Field(ge=1, le=10)
    environment: List[str]
    goals: List[str]
    availability: List[dict]
    equipment: List[str]
    injuries: List[dict] = []
    sleep_hours: float = Field(ge=4, le=12)
    stress_level: int = Field(ge=1, le=10)
    team_events: List[dict] = []
    notes: str = ""

class ContextAnalyzer:
    """Analysiert Kontext um passende Regeln zu triggern"""

    def analyze(self, profile: PlayerProfile, voice: VoiceInput) -> dict:
        context = {
            'post_match_recovery': self._check_post_match(voice.team_events),
            'pre_match_tapering': self._check_pre_match(voice.team_events),
            'injury_rehabilitation': len(voice.injuries) > 0,
            'high_stress': voice.stress_level >= 7,
            'poor_sleep': voice.sleep_hours < 6,
            'low_fitness_feel': voice.fitness_feel <= 5,
            'overtraining_risk': self._check_overtraining_risk(profile, voice)
        }
        return context

    def _check_post_match(self, team_events: List[dict]) -> bool:
        """Check if there was a match in last 72 hours"""
        now = datetime.now()
        for event in team_events:
            if event.get('type') == 'match':
                # Parse event date and check if within 72h
                # Implementation depends on date format
                pass
        return False

    def _check_pre_match(self, team_events: List[dict]) -> bool:
        """Check if there's a match in next 48 hours"""
        # Similar logic
        pass

    def _check_overtraining_risk(self, profile: PlayerProfile, voice: VoiceInput) -> bool:
        """Multiple risk factors combined"""
        risk_factors = 0

        if voice.fitness_feel <= 4:
            risk_factors += 2
        if voice.stress_level >= 8:
            risk_factors += 1
        if voice.sleep_hours < 6:
            risk_factors += 1
        if profile.training_frequency > 5:
            risk_factors += 1

        return risk_factors >= 3
```

### Phase 2: Query Construction & Retrieval

```python
# src/rag/retriever.py

from typing import List, Dict
import openai
from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue

class TrainingPlanRetriever:
    def __init__(self, qdrant_url: str, collection_name: str):
        self.client = QdrantClient(url=qdrant_url)
        self.collection = collection_name

    def retrieve_similar_plans(
        self,
        profile: PlayerProfile,
        voice: VoiceInput,
        context: dict,
        top_k: int = 5
    ) -> List[Dict]:
        """Retrieve similar training plans using hybrid search"""

        # 1. Create query text for semantic search
        query_text = self._build_query_text(profile, voice)

        # 2. Generate embedding
        query_embedding = self._get_embedding(query_text)

        # 3. Build metadata filters
        filters = self._build_filters(profile, voice, context)

        # 4. Search in Qdrant
        results = self.client.search(
            collection_name=self.collection,
            query_vector=query_embedding,
            query_filter=filters,
            limit=top_k,
            score_threshold=0.7  # Minimum similarity
        )

        return [
            {
                'plan_id': hit.id,
                'content': hit.payload['content'],
                'score': hit.score,
                'metadata': hit.payload['metadata']
            }
            for hit in results
        ]

    def _build_query_text(self, profile: PlayerProfile, voice: VoiceInput) -> str:
        """Create semantic query from profile + voice input"""
        query = f"""
        Trainingsplan für {profile.position}, Alter {profile.age},
        Erfahrung: {profile.experience_level}.
        Trainingsfrequenz: {profile.training_frequency}x pro Woche.
        Ziele: {', '.join(profile.goals)}.
        Schwächen: {', '.join(profile.weaknesses)}.
        Fokus-Bereiche: {', '.join(voice.goals)}.
        Verfügbare Ausrüstung: {', '.join(voice.equipment)}.
        """
        return query.strip()

    def _build_filters(self, profile: PlayerProfile, voice: VoiceInput, context: dict) -> Filter:
        """Build Qdrant filters based on profile and context"""

        conditions = []

        # Position filter (exact match)
        conditions.append(
            FieldCondition(
                key="metadata.position",
                match=MatchValue(value=profile.position)
            )
        )

        # Age range filter
        conditions.append(
            FieldCondition(
                key="metadata.age_min",
                range={
                    "lte": profile.age
                }
            )
        )
        conditions.append(
            FieldCondition(
                key="metadata.age_max",
                range={
                    "gte": profile.age
                }
            )
        )

        # Training frequency (±1 day tolerance)
        conditions.append(
            FieldCondition(
                key="metadata.training_frequency",
                range={
                    "gte": profile.training_frequency - 1,
                    "lte": profile.training_frequency + 1
                }
            )
        )

        # Context-based filters
        if context['post_match_recovery']:
            conditions.append(
                FieldCondition(
                    key="metadata.context.post_match_recovery",
                    match=MatchValue(value=True)
                )
            )

        if context['injury_rehabilitation']:
            conditions.append(
                FieldCondition(
                    key="metadata.context.injury_rehabilitation",
                    match=MatchValue(value=True)
                )
            )

        return Filter(must=conditions)

    def _get_embedding(self, text: str) -> List[float]:
        """Generate embedding using OpenAI"""
        response = openai.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding


class RulesRetriever:
    def __init__(self, qdrant_url: str, collection_name: str):
        self.client = QdrantClient(url=qdrant_url)
        self.collection = collection_name

    def retrieve_applicable_rules(
        self,
        profile: PlayerProfile,
        voice: VoiceInput,
        context: dict
    ) -> List[Dict]:
        """Retrieve rules that match current triggers"""

        # In real implementation, we'd check triggers in database
        # For now, simplified logic

        applicable_rules = []

        # Search for rules with semantic similarity to context
        query_text = self._build_context_query(profile, voice, context)
        query_embedding = self._get_embedding(query_text)

        results = self.client.search(
            collection_name=self.collection,
            query_vector=query_embedding,
            limit=10,
            score_threshold=0.6
        )

        # Filter by trigger conditions
        for hit in results:
            rule = hit.payload
            if self._check_triggers(rule['triggers'], profile, voice, context):
                applicable_rules.append({
                    'rule_id': hit.id,
                    'name': rule['name'],
                    'content': rule['content'],
                    'adjustments': rule['adjustments'],
                    'priority': rule.get('priority', 5)
                })

        # Sort by priority
        applicable_rules.sort(key=lambda x: x['priority'])

        return applicable_rules

    def _check_triggers(self, triggers: dict, profile: PlayerProfile, voice: VoiceInput, context: dict) -> bool:
        """Check if rule triggers are met"""

        # Example trigger checks
        if 'fitness_feel' in triggers:
            if 'max' in triggers['fitness_feel']:
                if voice.fitness_feel > triggers['fitness_feel']['max']:
                    return False

        if 'team_events' in triggers:
            if triggers['team_events'].get('match_within_hours'):
                if not context.get('post_match_recovery'):
                    return False

        # Add more trigger checks...

        return True

    def _build_context_query(self, profile: PlayerProfile, voice: VoiceInput, context: dict) -> str:
        """Build query based on context"""
        context_descriptions = []

        if context['post_match_recovery']:
            context_descriptions.append("nach intensivem Wettkampf")
        if context['injury_rehabilitation']:
            context_descriptions.append("Verletzungs-Rehabilitation")
        if context['high_stress']:
            context_descriptions.append("hoher Stress-Level")
        if context['poor_sleep']:
            context_descriptions.append("schlechter Schlaf")
        if context['overtraining_risk']:
            context_descriptions.append("Übertraining-Risiko")

        return f"Trainingsplan-Anpassung für: {', '.join(context_descriptions)}"

    def _get_embedding(self, text: str) -> List[float]:
        """Generate embedding using OpenAI"""
        response = openai.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        return response.data[0].embedding
```

### Phase 3: Enhanced Prompt Building

```python
# src/rag/prompt_builder_enhanced.py

from typing import List, Dict

class EnhancedPromptBuilder:
    def build_system_prompt(
        self,
        base_prompt: str,
        retrieved_plans: List[Dict],
        applicable_rules: List[Dict],
        profile: PlayerProfile,
        voice: VoiceInput
    ) -> str:
        """Build enhanced system prompt with RAG context"""

        prompt_parts = []

        # 1. Base Instructions
        prompt_parts.append(base_prompt)
        prompt_parts.append("\n\n---\n\n")

        # 2. Applicable Rules (highest priority)
        if applicable_rules:
            prompt_parts.append("## WICHTIGE TRAININGSREGELN (BEACHTEN!):\n\n")
            for rule in applicable_rules:
                prompt_parts.append(f"### {rule['name']}\n")
                prompt_parts.append(f"{rule['content']}\n\n")

                # Add adjustments
                adjustments = rule['adjustments']
                prompt_parts.append("**Anpassungen:**\n")

                if 'intensity_multiplier' in adjustments:
                    reduction = (1 - adjustments['intensity_multiplier']) * 100
                    prompt_parts.append(f"- Intensität um {reduction:.0f}% reduzieren\n")

                if 'focus_shift' in adjustments:
                    prompt_parts.append(f"- Fokus verschieben auf: {', '.join(adjustments['focus_shift'])}\n")

                if 'avoid_exercises' in adjustments:
                    prompt_parts.append(f"- VERMEIDEN: {', '.join(adjustments['avoid_exercises'])}\n")

                if 'recommended_exercises' in adjustments:
                    prompt_parts.append(f"- EMPFOHLEN: {', '.join(adjustments['recommended_exercises'])}\n")

                prompt_parts.append("\n")

            prompt_parts.append("---\n\n")

        # 3. Similar Training Plans (as examples)
        if retrieved_plans:
            prompt_parts.append("## REFERENZ-TRAININGSPLÄNE (als Orientierung):\n\n")
            prompt_parts.append("Hier sind bewährte Trainingspläne mit ähnlichen Anforderungen:\n\n")

            for i, plan in enumerate(retrieved_plans[:3], 1):  # Top 3
                prompt_parts.append(f"### Beispiel {i} (Relevanz: {plan['score']:.2f})\n")
                prompt_parts.append(f"**Metadaten:** {self._format_metadata(plan['metadata'])}\n\n")

                # Include shortened version of plan
                plan_preview = self._shorten_plan(plan['content'], max_lines=30)
                prompt_parts.append(f"```\n{plan_preview}\n```\n\n")

            prompt_parts.append("---\n\n")

        # 4. Final Instructions
        prompt_parts.append("## DEINE AUFGABE:\n\n")
        prompt_parts.append("Erstelle JETZT einen personalisierten Trainingsplan basierend auf:\n")
        prompt_parts.append("1. Den oben genannten REGELN (falls vorhanden, höchste Priorität!)\n")
        prompt_parts.append("2. Den Referenz-Beispielen als Orientierung\n")
        prompt_parts.append("3. Dem spezifischen Spielerprofil und Voice Input\n\n")
        prompt_parts.append("WICHTIG: Passe den Plan individuell an und kopiere NICHT einfach die Beispiele!\n")

        return "".join(prompt_parts)

    def _format_metadata(self, metadata: dict) -> str:
        """Format metadata for display"""
        parts = []
        if 'position' in metadata:
            parts.append(f"Position: {metadata['position']}")
        if 'training_frequency' in metadata:
            parts.append(f"Frequenz: {metadata['training_frequency']}x/Woche")
        if 'focus_areas' in metadata:
            parts.append(f"Fokus: {', '.join(metadata['focus_areas'])}")
        return " | ".join(parts)

    def _shorten_plan(self, content: str, max_lines: int = 30) -> str:
        """Shorten plan to max_lines"""
        lines = content.split('\n')
        if len(lines) <= max_lines:
            return content
        return '\n'.join(lines[:max_lines]) + "\n\n[... gekürzt ...]"
```

---

## Implementierungs-Roadmap

### Phase 1: Grundlagen (Woche 1-2)

1. **Setup Vector Database**
   - [ ] Qdrant installieren (Docker oder Cloud)
   - [ ] Collections erstellen (training_plans, rules)
   - [ ] Embedding-Pipeline aufsetzen (OpenAI API)

2. **Datenstrukturen**
   - [ ] Pydantic Models für Validation
   - [ ] Context Analyzer implementieren
   - [ ] Metadata Schema finalisieren

3. **Seed Data**
   - [ ] 20-30 hochwertige Trainingsplan-Templates erstellen
   - [ ] Nach Position, Frequenz, Fokus kategorisieren
   - [ ] 10-15 wichtige Regeln definieren
   - [ ] Alles in Vector DB indizieren

### Phase 2: RAG Pipeline (Woche 3-4)

4. **Retriever implementieren**
   - [ ] TrainingPlanRetriever mit Hybrid Search
   - [ ] RulesRetriever mit Trigger-Matching
   - [ ] Testing mit verschiedenen Queries

5. **Enhanced Prompt Builder**
   - [ ] System Prompt Assembly
   - [ ] Rule Application Logic
   - [ ] Example Formatting

6. **Integration in App**
   - [ ] RAG Orchestrator in app.py einbauen
   - [ ] UI für "RAG aktivieren/deaktivieren"
   - [ ] Side-by-side Vergleich (mit/ohne RAG)

### Phase 3: Persistenz & Tracking (Woche 5-6)

7. **PostgreSQL Setup**
   - [ ] Schema implementieren
   - [ ] Player Profiles Table
   - [ ] Training Plan History Table
   - [ ] Workload Tracking Table

8. **Feedback Loop**
   - [ ] User Rating System
   - [ ] Plan speichern für zukünftige RAG
   - [ ] Qualitäts-Metriken tracking

### Phase 4: Advanced Features (Woche 7-8)

9. **Belastungsmanagement**
   - [ ] ACWR Berechnung (Acute:Chronic Workload Ratio)
   - [ ] Automatische Übertraining-Detection
   - [ ] Dynamische Intensitäts-Anpassung

10. **Continuous Improvement**
    - [ ] Best Plans automatisch in RAG aufnehmen
    - [ ] A/B Testing Framework
    - [ ] Analytics Dashboard

---

## Technologie-Stack

### Vector Database
- **Primär:** Qdrant (Open Source, hohe Performance)
- **Alternative:** Pinecone (Managed, einfach zu skalieren)

### Embeddings
- **OpenAI:** `text-embedding-3-small` (1536 dims, $0.02/1M tokens)
- **Alternative:** `text-embedding-3-large` (3072 dims, bessere Qualität)

### Relational Database
- **PostgreSQL** mit pgvector Extension (Hybrid Search möglich)

### LLM Models
- **Primary:** Gemini 2.5 Flash (schnell, kostengünstig)
- **High Quality:** GPT-4o (für finale Plans)

### Framework
- **Streamlit** (bestehend, behalten)
- **LangChain** (optional, für komplexe RAG Pipelines)

---

## Kosten-Abschätzung

### Embedding Generation (einmalig für Seed Data)
- 30 Training Plans à 2000 Tokens = 60k Tokens
- 15 Rules à 1000 Tokens = 15k Tokens
- **Total:** 75k Tokens → ~$0.002

### Pro Generierung
- Query Embedding: 500 Tokens → $0.00001
- LLM Generation (Gemini): ~2000 Tokens → ~$0.0001
- **Total pro Plan:** < $0.001

### Vector DB (Qdrant Cloud)
- Free Tier: 1GB Storage (ausreichend für Start)
- Paid: $25/Monat für 5GB

### Gesamt-Kosten (pro Monat bei 1000 Generierungen)
- Embeddings: $0.01
- LLM Calls: $0.10
- Vector DB: $0 (Free Tier) oder $25
- **Total:** $0.11 - $25.11

---

## Sportwissenschaftliche Best Practices

### Periodisierung
Die RAG-Datenbank sollte Trainingspläne nach Periodisierungs-Prinzipien strukturieren:

1. **Makrozyklus** (Saison-Phase)
   - Vorbereitungsphase (Grundlagenausdauer, Kraft)
   - Wettkampfphase (Technik, Taktik, Spiel-Spezifisch)
   - Übergangsphase (Regeneration, Aktiverholung)

2. **Mesozyklus** (4-6 Wochen Blöcke)
   - Block 1: Grundlagen-Entwicklung
   - Block 2: Intensitäts-Steigerung
   - Block 3: Wettkampf-Spezifisch
   - Block 4: Tapering & Regeneration

3. **Mikrozyklus** (1 Woche)
   - Mo: Technik (60%)
   - Mi: Intensität (80%)
   - Fr: Taktik (70%)
   - So: Recovery (30%)

### Belastungssteuerung (ACWR)
```python
def calculate_acwr(recent_7_days: List[float], recent_28_days: List[float]) -> float:
    """
    Acute:Chronic Workload Ratio

    Optimal: 0.8 - 1.3
    Moderate Risk: 1.3 - 1.5
    High Risk: > 1.5 oder < 0.8
    """
    acute = sum(recent_7_days) / 7
    chronic = sum(recent_28_days) / 28

    return acute / chronic if chronic > 0 else 0
```

### Position-Spezifische Anforderungen

**Stürmer:**
- Schnelligkeit (Sprints, Richtungswechsel)
- Abschluss-Technik (Schuss, Kopfball)
- Explosivität (Antritt, Sprung)
- Positionsspiel (Laufen ohne Ball)

**Mittelfeld:**
- Ausdauer (12+ km pro Spiel)
- Pass-Präzision (kurz & lang)
- Übersicht & Spielverständnis
- Box-to-Box Fähigkeiten

**Verteidigung:**
- Zweikampf (Tackle, Kopfball)
- Stellungsspiel (Raum verteidigen)
- Antizipation (Gegner lesen)
- Spielaufbau (Pass aus Abwehr)

**Torwart:**
- Reflexe & Reaktionszeit
- Positionierung (Winkel verkürzen)
- Fangen & Fausten
- Kommunikation & Kommando

---

## Nächste Schritte

1. **Review & Approval** dieser Architektur
2. **Seed Data Creation** - 30 hochwertige Trainingsplan-Templates
3. **Vector DB Setup** - Qdrant lokal installieren
4. **Prototype Implementation** - Erste RAG Pipeline
5. **Testing & Iteration**

