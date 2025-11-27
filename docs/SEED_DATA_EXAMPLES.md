# Seed Data Examples für RAG-Datenbank

## Übersicht

Dieses Dokument enthält Beispiel-Templates für:
1. Hochwertige Trainingspläne (verschiedene Kategorien)
2. Trainingsregeln (regelbasierte Anpassungen)

Diese werden in die Vector Database indiziert für RAG-basierte Generierung.

---

## TRAININGSPLAN-TEMPLATES

### Template 1: Stürmer - 3x/Woche - Schusskraft & Schnelligkeit

```yaml
id: "plan_sturmer_3x_schusskraft_schnelligkeit"
category: "training_plan"

metadata:
  position: "Stürmer"
  training_frequency: 3
  sessions_per_week: 3
  minutes_per_session: 60

  focus_areas:
    - "Schusskraft"
    - "Schnelligkeit"
    - "Abschluss-Technik"
    - "Positionsspiel"

  age_min: 16
  age_max: 28
  experience_level: "intermediate"

  equipment_required:
    - "Field"
    - "Gym"
    - "Gewichte"
    - "Bälle"

  context:
    season_phase: "preparation"
    intensity_level: "high"
    post_match_recovery: false
    pre_match_tapering: false
    injury_rehabilitation: false

  quality_score: 9.2
  expert_reviewed: true
  source: "DFB Leistungszentrum"
  author: "Sportwissenschaftler Dr. Schmidt"

content: |
  # Trainingsplan: Stürmer - Schusskraft & Schnelligkeit (3x/Woche)

  ## Wochenübersicht

  **Ziele:**
  - Explosivkraft und Schusskraft steigern
  - Sprintgeschwindigkeit verbessern (erste 5-20m)
  - Abschluss-Technik unter Druck verfeinern
  - Positionsspiel und Timing optimieren

  **Struktur:**
  - Montag: Technik + Abschluss (70% Intensität)
  - Mittwoch: Kraft + Explosivität (85% Intensität)
  - Freitag: Schnelligkeit + Spielformen (75% Intensität)

  ---

  ## MONTAG: Technik & Abschluss-Training

  **Gesamtdauer:** 60 Minuten
  **Intensität:** 70%
  **Location:** Fußballplatz

  ### 1. Warm-up (15 Min)

  **Dynamisches Aufwärmen:**
  - 5 Min lockeres Joggen (Puls 120-130)
  - 3 Min Mobility Drills:
    - Hüftkreisen (10x pro Seite)
    - Beinpendel vorwärts/seitwärts (10x pro Seite)
    - Knieheben + Fersenkicks (2x 20m)
  - 5 Min Koordination mit Ball:
    - Ball-Jonglage (verschiedene Körperteile)
    - Dribblings durch Hütchen-Parcours
  - 2 Min progressive Sprints:
    - 3x 20m (50% → 70% → 85% Tempo)

  **Coaching Points:**
  - Bewegungsqualität vor Geschwindigkeit
  - Core stabil halten bei allen Bewegungen
  - Ball-Kontrolle auch bei hohem Tempo

  ### 2. Hauptteil - Abschluss-Technik (35 Min)

  #### 2.1 Torschuss-Übung: Präzision vor Kraft (12 Min)

  **Aufbau:**
  - 3 Hütchen in 16m Entfernung zum Tor (links, zentral, rechts)
  - Bälle an jedem Hütchen

  **Durchführung:**
  - 3x 5 Schüsse von jedem Hütchen (gesamt 45 Schüsse)
  - Zielbereiche im Tor markieren (Ecken = Punkte)
  - 80% Kraft, Fokus auf Platzierung

  **Variationen:**
  - Schuss mit Innenseite (Platzierung)
  - Schuss mit Spann (Kraft + Rotation)
  - Flache Schüsse (untere Ecken)
  - Hohe Schüsse (obere Ecken, Lupfer)

  **Coaching Points:**
  - Standbein neben Ball, Fußspitze zum Ziel
  - Körper über Ball (für flache Schüsse)
  - Durchschwingen nach Ballkontakt
  - Kopf über Ball, Augen auf Ball bis Kontakt

  **Intensität:** 7/10
  **Pausen:** 30 Sek zwischen Serien

  #### 2.2 Abschluss nach Dribbling (12 Min)

  **Aufbau:**
  - Starthütchen bei 25m
  - 3-4 Slalom-Hütchen
  - Abschluss aus 16m

  **Durchführung:**
  - Sprint mit Ball durch Hütchen
  - Tempodribbling (Ball eng führen)
  - Finten vor letztem Hütchen
  - Abschluss in Bewegung

  **Wiederholungen:**
  - 3 Serien à 5 Durchgänge
  - Pause: 60 Sek zwischen Serien

  **Variationen:**
  - Schuss direkt nach letztem Hütchen
  - Kurzer Richtungswechsel, dann Schuss
  - Schuss mit schwachem Fuß

  **Coaching Points:**
  - Ball nie mehr als 1m vom Fuß entfernt
  - Kopf hoch beim Dribbling (Tor sehen!)
  - Letzter Ballkontakt = Setup für Schuss
  - Explosiver Antritt nach Finten

  **Intensität:** 8/10

  #### 2.3 Abschluss unter Druck (11 Min)

  **Aufbau:**
  - 1 Verteidiger (50% Gegendruck)
  - Passgeber am Strafraum
  - Stürmer läuft Bewegungen

  **Szenarien:**
  1. Ball in Lauf, direkter Schuss (10x)
  2. Ball annehmen, Verteidiger abschirmen, drehen, Schuss (10x)
  3. Doppelpass mit Passgeber, Abschluss (10x)
  4. Flanke von außen, Kopfball/Direktschuss (10x)

  **Coaching Points:**
  - Körper zwischen Ball und Verteidiger
  - Schnelle Ballverarbeitung (max. 2 Kontakte)
  - Timing der Läufe (nicht im Abseits!)
  - Nach Schuss sofort neu positionieren

  **Intensität:** 8/10
  **Pause:** 90 Sek nach jedem Szenario

  ### 3. Cool-down (10 Min)

  - 5 Min lockeres Auslaufen (Puls runter auf 100-110)
  - 5 Min Stretching (Fokus: Beine, Hüfte, Rücken):
    - Oberschenkel-Vorderseite (Quadriceps): 30 Sek pro Seite
    - Oberschenkel-Rückseite (Hamstrings): 30 Sek pro Seite
    - Hüftbeuger: 30 Sek pro Seite
    - Waden: 30 Sek pro Seite
    - Gesäßmuskulatur: 30 Sek pro Seite

  **Coaching Points:**
  - Kein dynamisches Stretching, nur statisch halten
  - Keine Schmerzgrenze überschreiten (Dehnung spüren, nicht Schmerz)
  - Ruhig atmen, entspannen

  ---

  ## MITTWOCH: Kraft & Explosivität

  **Gesamtdauer:** 60 Minuten
  **Intensität:** 85%
  **Location:** Gym + Platz

  ### 1. Warm-up (10 Min)

  **Allgemein:**
  - 5 Min Rudergerät oder Laufband (moderate Intensität)
  - 5 Min Mobility + Aktivierung:
    - Hüftkreisen: 2x 10 pro Seite
    - Bodyweight Squats: 2x 15
    - Ausfallschritte: 2x 10 pro Seite
    - Plank: 2x 30 Sek

  ### 2. Hauptteil - Krafttraining (40 Min)

  #### 2.1 Unterkörper Kraft - Schwerpunkt Explosivität (25 Min)

  **Übung 1: Kniebeugen (Squats)**
  - 4 Sätze x 6-8 Wiederholungen
  - Gewicht: 70-80% von 1RM (One Rep Max)
  - Pause: 2 Min zwischen Sätzen
  - Tempo: Langsam runter (3 Sek), explosiv hoch (1 Sek)

  **Coaching Points:**
  - Füße schulterbreit, Zehen leicht nach außen
  - Knie über Fußspitzen (nicht nach innen fallen!)
  - Rücken gerade, Core angespannt
  - Tief genug (Hüfte unter Knie-Höhe)

  **Übung 2: Bulgarian Split Squats (einbeinig)**
  - 3 Sätze x 8 Wiederholungen pro Bein
  - Gewicht: Kurzhanteln oder Langhantel
  - Pause: 90 Sek

  **Coaching Points:**
  - Vorderes Knie nicht über Zehen schieben
  - Oberkörper aufrecht
  - Core stabil halten

  **Übung 3: Box Jumps (Explosivität)**
  - 4 Sätze x 5 Wiederholungen
  - Box-Höhe: 50-70cm (je nach Level)
  - Pause: 90 Sek

  **Coaching Points:**
  - Arme schwingen für Momentum
  - Weiche Landung (Knie beugen)
  - Vollständig zurückspringen (nicht absteigen)
  - Maximale Explosivität bei jedem Jump

  **Übung 4: Nordic Hamstring Curls**
  - 3 Sätze x 6-8 Wiederholungen
  - Assistiert falls nötig (Partner hält Füße)
  - Pause: 2 Min

  **Coaching Points:**
  - Langsam und kontrolliert nach vorne
  - Hamstrings maximal anspannen
  - Verletzungsprävention (wichtig für Sprinter!)

  #### 2.2 Core & Stabilität (15 Min)

  **Circuit (3 Runden):**
  1. Plank: 45 Sek
  2. Russian Twists mit Medizinball (5kg): 20x
  3. Dead Bug: 30 Sek
  4. Side Plank: 30 Sek pro Seite
  5. Mountain Climbers: 30 Sek

  **Pause:** 60 Sek zwischen Runden

  **Coaching Points:**
  - Qualität vor Quantität
  - Core immer angespannt
  - Keine Ausweichbewegungen im unteren Rücken

  ### 3. Cool-down (10 Min)

  - 5 Min leichtes Cardio (Puls runter)
  - 5 Min Foam Rolling:
    - Quadriceps: 60 Sek pro Seite
    - IT-Band: 60 Sek pro Seite
    - Hamstrings: 60 Sek pro Seite
    - Waden: 60 Sek pro Seite

  ---

  ## FREITAG: Schnelligkeit & Spielformen

  **Gesamtdauer:** 60 Minuten
  **Intensität:** 75%
  **Location:** Fußballplatz

  ### 1. Warm-up (12 Min)

  **Dynamisch & Fußball-Spezifisch:**
  - 5 Min lockeres Joggen mit Ball am Fuß
  - 4 Min Schnelligkeits-Vorübungen:
    - High Knees: 2x 20m
    - Butt Kicks: 2x 20m
    - A-Skips: 2x 20m
    - Seitwärts-Laufen: 2x 20m (beide Richtungen)
  - 3 Min Sprint-Technik:
    - 3x 15m Beschleunigung (70%, 80%, 90%)
    - Fokus: Armeinsatz, Knieheben, Fußaufsatz

  ### 2. Hauptteil - Schnelligkeit (35 Min)

  #### 2.1 Linearer Sprint (10 Min)

  **Übung: 20m Sprints mit fliegendem Start**
  - 6 Durchgänge à 20m
  - Start: 5m Anlauf, dann maximaler Sprint über 20m
  - Pause: 2 Min (vollständige Regeneration wichtig!)

  **Coaching Points:**
  - Erste 3 Schritte: kurz und kraftvoll (Beschleunigung)
  - Oberkörper leicht nach vorne geneigt
  - Arme aktiv schwingen (90° Winkel)
  - Maximale Intensität (100%!)

  **Intensität:** 10/10

  #### 2.2 Richtungswechsel & Agilität (12 Min)

  **Übung: T-Drill**
  - Aufbau: T-Form mit Hütchen (5m vorwärts, 5m links, 5m rechts)
  - Durchführung:
    1. Sprint vorwärts zu Hütchen 1
    2. Shuffle seitwärts nach links (Hütchen 2)
    3. Shuffle nach rechts (Hütchen 3)
    4. Shuffle zurück zu Hütchen 1
    5. Rückwärtslauf zur Startlinie

  **Wiederholungen:**
  - 6 Durchgänge (alternierend: Start nach links, Start nach rechts)
  - Pause: 90 Sek

  **Coaching Points:**
  - Tiefer Körperschwerpunkt beim Shuffle
  - Schnelle Fußarbeit
  - Knie gebeugt, auf Fußballen
  - Kopf hoch, Augen nach vorne

  **Intensität:** 9/10

  #### 2.3 Fußball-Spezifische Schnelligkeit (13 Min)

  **Übung: Sprint + Abschluss (mit Ball)**
  - Start: 25m vom Tor
  - Ball wird 15m nach vorne gespielt (Pass in Lauf)
  - Explosiver Sprint, Ball kontrollieren, Abschluss

  **Variationen:**
  1. Ball zentral → direkter Schuss (5x)
  2. Ball links → diagonaler Lauf, Schuss (5x)
  3. Ball rechts → diagonaler Lauf, Schuss (5x)
  4. Ball + Verteidiger (passiv) → unter Druck abschließen (5x)

  **Pause:** 60 Sek zwischen Variationen

  **Coaching Points:**
  - Maximaler Sprint (90-95%)
  - Erster Ballkontakt = Setup für Schuss
  - Nicht abbremsen, durch den Ball schießen
  - Timing zwischen Sprint und Ballkontrolle

  **Intensität:** 9/10

  ### 3. Spielform - Small-Sided Game (13 Min)

  **Format:** 4 vs 4 auf kleinem Feld (30x20m)

  **Regeln:**
  - 2x 5 Min (2 Min Pause)
  - 2 Tore mit Torhüter
  - Fokus: Schnelle Umschaltmomente, Tiefenläufe, Abschlussaktionen

  **Coaching Points:**
  - Hohe Intensität, viele Sprints
  - Direkte Pässe in die Tiefe
  - Stürmer: Bewegung zwischen den Linien
  - Nach Ballverlust sofort Gegenpressing

  **Intensität:** 8/10

  ### 4. Cool-down (10 Min)

  - 5 Min lockeres Auslaufen
  - 5 Min Stretching (wie Montag)

  ---

  ## REGENERATION & ERNÄHRUNG

  ### Zwischen den Trainingseinheiten:

  - **Aktive Regeneration:** 20-30 Min lockeres Joggen, Radfahren oder Schwimmen
  - **Schlaf:** Mind. 8 Stunden pro Nacht
  - **Hydration:** 2.5-3 Liter Wasser/Tag
  - **Foam Rolling:** 10-15 Min täglich

  ### Ernährung:

  **Post-Training (innerhalb 30 Min):**
  - Protein: 20-30g (Shake, Hähnchen, Fisch)
  - Kohlenhydrate: 0.5-0.8g pro kg Körpergewicht (Banane, Reis, Nudeln)

  **Allgemein:**
  - Protein: 1.6-2.0g pro kg Körpergewicht/Tag
  - Kohlenhydrate: 5-7g pro kg Körpergewicht/Tag
  - Gesunde Fette: Avocado, Nüsse, Olivenöl
  - Viel Gemüse & Obst (Vitamine, Mineralien)

  ---

  ## PROGRESSION (Folgewochen)

  **Woche 2-3:**
  - Intensität steigern: +5-10%
  - Volumen beibehalten
  - Gewichte im Gym: +2.5-5kg falls möglich

  **Woche 4:**
  - Deload-Woche (Volumen -30%, Intensität -20%)
  - Regeneration priorisieren
  - Technik-Fokus statt Kraft

  **Woche 5-8:**
  - Neuer Zyklus mit höherem Basis-Niveau
  - Neue Übungen einführen (Variation)
  - Messungen: Sprint-Zeiten, Sprunghöhe, Schussgeschwindigkeit

  ---

  ## WICHTIGE HINWEISE

  ⚠️ **Verletzungsprävention:**
  - Bei Schmerzen SOFORT pausieren
  - Warm-up niemals überspringen
  - Progressive Steigerung (nicht zu schnell!)
  - Regeneration ist Teil des Trainings

  📊 **Tracking:**
  - Trainingslog führen (Datum, Übungen, Gefühl 1-10)
  - Sprint-Zeiten messen (alle 2 Wochen)
  - Schuss-Geschwindigkeit testen (wenn möglich)

  💪 **Motivation:**
  - Visualisiere Erfolg (Tore im wichtigen Spiel!)
  - Setze konkrete Ziele (z.B. "20m Sprint in 2.9 Sek")
  - Trainiere mit Partner für gegenseitige Motivation
```

---

### Template 2: Mittelfeld - 4x/Woche - Ausdauer & Passspiel

```yaml
id: "plan_mittelfeld_4x_ausdauer_passspiel"
category: "training_plan"

metadata:
  position: "Mittelfeld"
  training_frequency: 4
  sessions_per_week: 4
  minutes_per_session: 75

  focus_areas:
    - "Ausdauer"
    - "Passspiel"
    - "Spielübersicht"
    - "Box-to-Box Fähigkeiten"

  age_min: 18
  age_max: 30
  experience_level: "advanced"

  equipment_required:
    - "Field"
    - "Track"
    - "Gym"
    - "Hütchen"

  context:
    season_phase: "competition"
    intensity_level: "high"
    post_match_recovery: false
    pre_match_tapering: false
    injury_rehabilitation: false

  quality_score: 9.5
  expert_reviewed: true
  source: "Bundesliga Leistungsdiagnostik"

content: |
  # Trainingsplan: Mittelfeld - Ausdauer & Passspiel (4x/Woche)

  ## Wochenübersicht

  **Ziele:**
  - Aerobe Ausdauer auf Elite-Niveau (12+ km/Spiel)
  - Pass-Präzision unter Druck verbessern
  - Spielübersicht und Entscheidungsfindung optimieren
  - Box-to-Box Fähigkeiten (Defensive ↔ Offensive)

  **Struktur:**
  - Montag: Ausdauer-Basis (70% Intensität)
  - Dienstag: Technik + Passspiel (65% Intensität)
  - Donnerstag: Intervall-Training + Taktik (85% Intensität)
  - Samstag: Spielformen + Wettkampf-Simulation (80% Intensität)

  ---

  ## MONTAG: Aerobe Ausdauer (Long Run)

  **Gesamtdauer:** 75 Minuten
  **Intensität:** 70%
  **Location:** Laufbahn oder Platz

  ### 1. Warm-up (10 Min)
  - 5 Min lockeres Joggen
  - 5 Min Mobility (Hüfte, Beine)

  ### 2. Hauptteil - Continuous Run (55 Min)

  **Format:** Steady State Cardio
  **Dauer:** 55 Minuten durchgehend
  **Herzfrequenz:** 140-155 bpm (70-75% HRmax)
  **Pace:** Konversationstempo (kann noch sprechen)

  **Variation:**
  - Alternativ: Intervall-Fartlek
    - 5 Min gemütlich (HR 130)
    - 3 Min moderat (HR 150)
    - 2 Min zügig (HR 165)
    - Wiederholen: 6 Runden

  **Coaching Points:**
  - Gleichmäßiges Tempo halten
  - Atmung kontrollieren (2-2 Rhythmus: 2 Schritte ein, 2 aus)
  - Aufrechte Laufhaltung
  - Mentale Stärke aufbauen

  ### 3. Cool-down (10 Min)
  - 5 Min Auslaufen
  - 5 Min Stretching

  **Adaptionen für verschiedene Level:**
  - Anfänger: 40 Min, HR 130-145
  - Fortgeschritten: 60 Min, HR 145-160
  - Elite: 75 Min, HR 150-165

  ---

  ## DIENSTAG: Technik & Passspiel

  [... vollständiger Tag mit Pass-Übungen, Technik-Zirkeln, etc.]

  ---

  ## DONNERSTAG: High-Intensity Intervall Training (HIIT)

  [... HIIT-Session mit 10x 400m Sprints @ 85%, Pause 90 Sek, etc.]

  ---

  ## SAMSTAG: Taktische Spielformen

  [... Positionsspiel, 8vs8, Wettkampf-Simulation...]

  ---

  ## SONNTAG: Regeneration

  **Optionale Aktivitäten:**
  - Schwimmen (30 Min)
  - Yoga (45 Min)
  - Radfahren locker (60 Min)
  - Oder: Vollständiger Ruhetag

  ---

  [Rest des Plans ähnlich detailliert wie Template 1...]
```

---

## TRAININGSREGELN (für Regelbasierte Anpassung)

### Regel 1: Post-Match Recovery Protocol

```yaml
id: "rule_post_match_recovery"
category: "recovery_management"
priority: 1  # Höchste Priorität

metadata:
  name: "Post-Match Recovery Protocol"
  description: "Trainingsanpassung nach intensivem Wettkampf"

  triggers:
    team_events:
      match_within_hours: 72
      match_intensity: ["high", "medium"]
      playing_time_min: 45

    fitness_feel:
      max: 6

    # Optional zusätzliche Trigger (UND-Verknüpfung)
    stress_level:
      min: 5

  adjustments:
    intensity_multiplier: 0.6      # 40% Reduktion
    volume_multiplier: 0.7         # 30% Reduktion
    duration_multiplier: 0.8       # 20% kürzer

    focus_shift:
      - "Regeneration"
      - "Mobilität"
      - "Aktive Erholung"
      - "Low-Intensity Cardio"
      - "Stretching"

    avoid_exercises:
      - "Sprints"
      - "Plyometrics"
      - "High Impact Jumps"
      - "Intensive Zweikämpfe"
      - "Krafttraining >70% 1RM"

    recommended_exercises:
      - "Aqua Jogging (20-30 Min)"
      - "Yoga / Pilates"
      - "Foam Rolling (15 Min)"
      - "Light Jogging (60-70% HRmax, 20 Min)"
      - "Stretching & Mobility Work"
      - "Pool Recovery Session"

    rest_days_recommended: 1

    nutrition_recommendations:
      - "Erhöhte Protein-Zufuhr (2.0g/kg)"
      - "Kohlenhydrate für Glykogen-Auffüllung"
      - "Omega-3 (Entzündungshemmung)"
      - "Viel Wasser + Elektrolyte"

content: |
  # Post-Match Recovery Protocol

  ## Wissenschaftlicher Hintergrund

  Nach einem intensiven Wettkampf (Match mit >45 Min Spielzeit und hoher Intensität)
  benötigt der Körper 48-72 Stunden für vollständige physiologische Regeneration:

  - **Muskuläre Mikrorisse:** 24-48h Heilungszeit
  - **Glykogen-Speicher:** 24-36h zum Auffüllen
  - **ZNS (Zentrales Nervensystem):** 48-72h Recovery
  - **Inflammatorische Marker:** 36-48h bis Normalisierung

  ## Anpassungen für Trainingsplan

  ### Tag 1 nach Match (24-48h post):

  **NUR Regeneratives Training:**
  - 20-30 Min Aqua Jogging oder leichtes Radfahren (HR <130)
  - 15 Min Foam Rolling (Fokus: Beine, Rücken)
  - 20 Min Stretching & Yoga
  - Kein Krafttraining, keine Sprints!

  ### Tag 2 nach Match (48-72h post):

  **Leichtes Technik-Training:**
  - 10 Min Warm-up (sehr locker)
  - 20 Min Ball-Arbeit (Pass-Übungen, niedrige Intensität)
  - 15 Min Koordination & Technik
  - 10 Min Cool-down + Stretching
  - Gesamtintensität: MAX 60%

  ### Tag 3 nach Match (72h+ post):

  **Rückkehr zu normalem Training möglich:**
  - Aber: Intensität langsam steigern (70% → 80% → 100%)
  - Volumen reduziert halten (erste Session nach Recovery)
  - Auf Körpersignale achten (Müdigkeit, Muskelkater)

  ## Wenn zusätzliche Risikofaktoren vorhanden:

  **Kombination: Match + schlechter Schlaf (<6h) + hoher Stress (≥7):**
  → Zusätzlicher Ruhetag empfohlen
  → Intensität um weitere 20% reduzieren
  → Focus auf Schlaf-Optimierung & Stress-Management

  ## Monitoring:

  - **HRV (Heart Rate Variability):** Sollte innerhalb 10% von Baseline sein
  - **Fitness Feel:** Mind. 6/10 vor Rückkehr zu >70% Intensität
  - **Muskelkater:** Sollte abgeklungen sein (<3/10)

  ## Referenzen:

  - Smith et al. (2020): "Post-Match Recovery in Elite Soccer"
  - UEFA Training Guidelines (2023)
  - Nédélec et al. (2012): "Recovery in Soccer: Part I"
```

---

### Regel 2: Pre-Match Tapering

```yaml
id: "rule_pre_match_tapering"
category: "performance_optimization"
priority: 2

metadata:
  name: "Pre-Match Tapering Strategy"
  description: "Trainingsanpassung vor wichtigem Wettkampf"

  triggers:
    team_events:
      match_within_hours: 48
      match_importance: ["high", "critical"]  # Optional field

    # Kein fitness_feel Trigger (unabhängig davon)

  adjustments:
    intensity_multiplier: 1.0      # Intensität NICHT reduzieren
    volume_multiplier: 0.5         # Aber: Volumen halbieren!
    duration_multiplier: 0.6       # 40% kürzer

    focus_shift:
      - "Taktik & Spielformen"
      - "Technik (ohne Ermüdung)"
      - "Mentale Vorbereitung"
      - "Set Pieces (Standards)"

    avoid_exercises:
      - "Schweres Krafttraining"
      - "Lange Ausdauerläufe (>30 Min)"
      - "Neue/unbekannte Übungen"
      - "Hohe Verletzungsrisiko-Übungen"

    recommended_exercises:
      - "Kurze, knackige Passübungen"
      - "Positionsspiel (reduzierte Zeit)"
      - "Freistoß- & Eckball-Training"
      - "Torschuss-Übungen (moderate Volumen)"
      - "Taktik-Besprechung & Video-Analyse"

    rest_days_recommended: 0  # Training ja, aber angepasst

content: |
  # Pre-Match Tapering Strategy

  ## Prinzip: Fresh Legs, Sharp Mind

  Ziel ist es, mit **maximaler Frische** und **optimaler Nervensystem-Bereitschaft**
  in den Wettkampf zu gehen, während gleichzeitig Technik und Taktik geschärft bleiben.

  ## 48h vor Match (T-2):

  **Trainingseinheit: 40-45 Min**
  - Warm-up: 10 Min (dynamisch)
  - Technik & Passspiel: 15 Min (hohe Qualität, niedriges Volumen)
  - Positionsspiel: 10 Min (7v7, Fokus auf Taktik)
  - Freistöße & Ecken: 10 Min
  - Cool-down: 5 Min

  **Intensität:** 70-75% (feel good, nicht erschöpfend)

  ## 24h vor Match (T-1):

  **Trainingseinheit: 30 Min**
  - Warm-up: 10 Min (leicht, locker)
  - Taktik-Walkthrough: 10 Min (ohne Ball, Positionen besprechen)
  - Kurze Aktivierung: 5 Min (kurze Sprints, Ball-Jonglage)
  - Cool-down: 5 Min

  **Intensität:** 60% (Aktivierung, nicht Training!)

  **Zusätzlich:**
  - Video-Analyse des Gegners (30 Min)
  - Mentale Vorbereitung (Visualisierung)
  - Früh ins Bett (9+ Stunden Schlaf)

  ## Am Match-Tag (T-0):

  **Morgens (wenn Nachmittags-Match):**
  - 15 Min lockeres Joggen + Stretching
  - Oder: Komplett Ruhe (individuell)

  **Pre-Match Warm-up (60 Min vor Kick-off):**
  - Standard Team-Aufwärmprogramm

  ## Ernährung:

  **T-2 (48h vor Match):**
  - Kohlenhydrate erhöhen (Pasta, Reis, Kartoffeln)
  - Protein moderat (1.5g/kg)
  - Viel trinken (Hydration starten)

  **T-1 (24h vor Match):**
  - Weiter Carb-Loading
  - Leichte Mahlzeiten (gut verdaulich)
  - Letzte große Mahlzeit: Mind. 3h vor dem Schlafengehen

  **T-0 (Match-Tag):**
  - Frühstück: 3-4h vor Match (Haferflocken, Banane, Toast)
  - Letzte Mahlzeit: 2-3h vor Kick-off (leicht verdaulich)
  - Hydration: Kontinuierlich trinken

  ## Referenzen:

  - Mujika & Padilla (2003): "Scientific Basis for Precompetition Tapering"
  - UEFA Pre-Match Preparation Guidelines
```

---

### Regel 3: Injury Rehabilitation - Return to Play

```yaml
id: "rule_injury_rehabilitation_rtp"
category: "injury_management"
priority: 1

metadata:
  name: "Return to Play Protocol (nach Verletzung)"
  description: "Stufenweises Comeback-Training nach Verletzung"

  triggers:
    injuries:
      has_active_injury: false       # Verletzung ausgeheilt
      return_to_play_phase: true     # Aber noch in Rehab-Phase

    fitness_feel:
      min: 5                          # Mind. 5/10 (sonst noch nicht bereit)

  adjustments:
    intensity_multiplier: 0.7        # Start bei 70%
    volume_multiplier: 0.6           # Reduziertes Volumen
    duration_multiplier: 0.7

    focus_shift:
      - "Rehabilitation & Stabilität"
      - "Grundlagen-Ausdauer"
      - "Koordination & Propriozeption"
      - "Kraft-Aufbau (verletzter Bereich)"

    avoid_exercises:
      - "High Impact Jumps (initial)"
      - "Maximale Sprints (>90%)"
      - "Intensive Zweikämpfe"
      - "Risiko-Bewegungen für verletzte Region"

    recommended_exercises:
      - "Aqua Jogging / Schwimmen"
      - "Radfahren (low impact)"
      - "Stabilisations-Übungen"
      - "Propriozeptives Training (Wackelbretter, etc.)"
      - "Leichtes Krafttraining (20-50% 1RM → progressiv)"

content: |
  # Return to Play Protocol

  ## Phasen-Modell (nach Sprunggelenk-Verletzung als Beispiel)

  ### Phase 1: Initial Rehabilitation (Woche 1-2)

  **Ziel:** Mobilität wiederherstellen, Schwellung reduzieren

  - Passive Mobilisation
  - Isometrische Übungen (statisch, kein Bewegung)
  - Eis + Kompression
  - Kein Gewicht auf verletztem Fuß (falls Sprunggelenk)

  **Kriterium für Phase 2:**
  - Schmerzfrei bei Alltagsbewegungen
  - Schwellung <50% vs. andere Seite

  ### Phase 2: Frühe Rehabilitation (Woche 3-4)

  **Ziel:** Kraft-Aufbau, Range of Motion

  **Training:**
  - Aqua Jogging: 20 Min/Tag
  - Leichtes Radfahren: 30 Min
  - Propriozeptive Übungen: Balance-Board (5 Min, 3x täglich)
  - Kraft: Theraband-Übungen für Sprunggelenk

  **Kriterium für Phase 3:**
  - Keine Schmerzen bei normalen Gehen
  - 80% Range of Motion vs. gesunde Seite

  ### Phase 3: Späte Rehabilitation (Woche 5-6)

  **Ziel:** Return to Running

  **Training:**
  - Joggen (gerades Laufen): Start 10 Min → steigern zu 30 Min
  - Kraft: Einbeiniges Calf Raises, Squats (Bodyweight)
  - Koordination: Leiter-Übungen (langsam)
  - Radfahren: 45 Min

  **Kriterium für Phase 4:**
  - Schmerzfrei beim Joggen (30 Min)
  - Kraft ≥70% vs. gesunde Seite (Dynamometer)

  ### Phase 4: Return to Training (Woche 7-8)

  **Ziel:** Sport-spezifische Bewegungen

  **Training:**
  - Lauf-Übungen: Sprints (50%, 70%, 85% progressiv)
  - Richtungswechsel: Slalom, T-Drill (moderate Geschwindigkeit)
  - Ball-Arbeit: Pass-Übungen, Dribbling
  - Kraft: Squats mit Gewicht (50-60% 1RM)

  **Kriterium für Phase 5:**
  - Schmerzfrei bei Richtungswechseln
  - Keine Schwellung nach Training

  ### Phase 5: Return to Play (Woche 9-10)

  **Ziel:** Vollständige Wettkampf-Bereitschaft

  **Training:**
  - Team-Training (reduzierte Intensität/Dauer initial)
  - Spielformen: 5v5, 7v7 (moderate Zweikämpfe)
  - Progressiv steigern zu vollem Training

  **Kriterium für Match:**
  - Vollständig schmerzfrei bei allen Bewegungen
  - Kraft ≥90% vs. gesunde Seite
  - Subjektives Vertrauen in verletzte Region (psychological readiness)

  ## Wichtig:

  - **Keine Phase überspringen!**
  - **Bei Schmerz zurück zu vorheriger Phase**
  - **Ärztliche Freigabe vor Return to Play**

  ## Referenzen:

  - FIFA 11+ Injury Prevention Program
  - UEFA Return to Play Guidelines
  - Sports Medicine Australia: RTP Framework
```

---

### Regel 4: Übertraining-Prevention

```yaml
id: "rule_overtraining_prevention"
category: "load_management"
priority: 1

metadata:
  name: "Übertraining Prevention & Load Management"
  description: "Automatische Reduktion bei Übertrainings-Risiko"

  triggers:
    # Multiple Faktoren kombiniert (UND-Verknüpfung)
    fitness_feel:
      max: 4

    stress_level:
      min: 7

    sleep_hours:
      max: 6

    # Optional: HRV-Daten (wenn verfügbar)
    hrv_score:
      below_baseline_percent: 15  # 15% unter Baseline

  adjustments:
    intensity_multiplier: 0.5      # 50% Reduktion!
    volume_multiplier: 0.6
    duration_multiplier: 0.6

    focus_shift:
      - "Regeneration (höchste Priorität)"
      - "Schlaf-Optimierung"
      - "Stress-Management"
      - "Ernährung & Hydration"

    avoid_exercises:
      - "Alle High-Intensity Workouts"
      - "Krafttraining >60% 1RM"
      - "Sprints"
      - "Wettkampf-Situationen"

    recommended_exercises:
      - "Spazieren gehen (30-60 Min)"
      - "Yoga / Meditation"
      - "Leichtes Schwimmen"
      - "Foam Rolling + Stretching"
      - "Optional: Kompletter Ruhetag"

    rest_days_recommended: 2

content: |
  # Übertraining Prevention Protocol

  ## Warnsignale für Übertraining:

  **Physiologische Marker:**
  - Fitness Feel ≤4/10 (anhaltend)
  - Erhöhter Ruhe-Puls (>10 bpm über Baseline)
  - HRV deutlich reduziert (>10% unter Baseline)
  - Muskelkater der nicht abklingt (>3 Tage)
  - Erhöhte Infektanfälligkeit

  **Psychologische Marker:**
  - Stress-Level ≥7/10
  - Schlafprobleme (<6h oder schlechte Qualität)
  - Motivationsverlust
  - Reizbarkeit, Stimmungsschwankungen
  - Angst vor Training

  **Performance-Marker:**
  - Leistungsabfall (langsamere Sprint-Zeiten)
  - Längere Recovery zwischen Intervallen
  - Technik-Fehler nehmen zu
  - Konzentrationsprobleme

  ## Sofort-Maßnahmen:

  ### 1. Training drastisch reduzieren (48-72h)
  - NUR regenerative Aktivitäten
  - Keine Intensität >60%
  - Fokus auf Entspannung

  ### 2. Schlaf priorisieren
  - Mind. 9 Stunden Schlaf anstreben
  - Power Naps (20-30 Min) tagsüber
  - Schlaf-Hygiene optimieren:
    - Kein Handy 1h vor Schlaf
    - Dunkles, kühles Zimmer (16-18°C)
    - Regelmäßige Schlafenszeiten

  ### 3. Ernährung anpassen
  - Erhöhte Kohlenhydrate (Energie-Boost)
  - Protein: 2.0g/kg (Muskel-Repair)
  - Mikronährstoffe: Vitamin C, D, Magnesium, Zink
  - Viel Wasser (3+ Liter)

  ### 4. Stress-Management
  - Meditation (10-15 Min täglich)
  - Atemübungen (Box Breathing: 4-4-4-4)
  - Soziale Unterstützung (Freunde, Familie)
  - Optional: Psychologe/Mental Coach

  ### 5. Monitoring
  - HRV täglich messen (am Morgen)
  - Trainingslog: Fitness Feel, Schlaf, Stress trackieren
  - Ruhe-Puls jeden Morgen

  ## Return to Normal Training:

  **Kriterien:**
  - Fitness Feel ≥6/10 (an 2 aufeinanderfolgenden Tagen)
  - Schlaf ≥7h (mind. 3 Nächte)
  - Stress-Level ≤5/10
  - HRV zurück zu Baseline (±5%)

  **Progression:**
  - Woche 1: 60% Intensität, 70% Volumen
  - Woche 2: 75% Intensität, 85% Volumen
  - Woche 3: 90% Intensität, 95% Volumen
  - Woche 4: 100% (wenn alles ok)

  ## Langfristige Prävention:

  - **Periodisierung:** 3 Wochen Belastung, 1 Woche Deload
  - **ACWR:** Acute:Chronic Workload Ratio im Bereich 0.8-1.3 halten
  - **Ruhetage:** Mind. 1-2 pro Woche (komplett oder aktiv)
  - **Variabilität:** Nicht jede Woche gleich (Peaks & Valleys)

  ## Referenzen:

  - Meeusen et al. (2013): "Prevention, Diagnosis, and Treatment of Overtraining"
  - Halson & Jeukendrup (2004): "Does Overtraining Exist?"
  - UEFA Elite Club Injury Study
```

---

## Verwendung der Seed-Daten

### Indizierung in Qdrant (Beispiel-Code)

```python
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
import openai
import yaml

# 1. Qdrant Client initialisieren
client = QdrantClient(url="http://localhost:6333")

# 2. Collection erstellen
client.create_collection(
    collection_name="training_plans",
    vectors_config=VectorParams(
        size=1536,  # OpenAI text-embedding-3-small
        distance=Distance.COSINE
    )
)

# 3. Training Plan laden
with open('seed_data/plan_sturmer_3x_schusskraft_schnelligkeit.yaml') as f:
    plan_data = yaml.safe_load(f)

# 4. Embedding generieren
content = plan_data['content']
embedding_response = openai.embeddings.create(
    model="text-embedding-3-small",
    input=content
)
embedding = embedding_response.data[0].embedding

# 5. In Qdrant speichern
client.upsert(
    collection_name="training_plans",
    points=[
        PointStruct(
            id=plan_data['id'],
            vector=embedding,
            payload={
                'content': content,
                'metadata': plan_data['metadata']
            }
        )
    ]
)
```

### Retrieval-Beispiel

```python
# Query: "Trainingsplan für Stürmer, 3x Woche, Schusskraft"
query = "Trainingsplan für Stürmer, 3x pro Woche, Fokus auf Schusskraft und Schnelligkeit"

# Embedding für Query
query_embedding = openai.embeddings.create(
    model="text-embedding-3-small",
    input=query
).data[0].embedding

# Search in Qdrant mit Metadata Filters
from qdrant_client.models import Filter, FieldCondition, MatchValue

results = client.search(
    collection_name="training_plans",
    query_vector=query_embedding,
    query_filter=Filter(
        must=[
            FieldCondition(key="metadata.position", match=MatchValue(value="Stürmer")),
            FieldCondition(key="metadata.training_frequency", match=MatchValue(value=3))
        ]
    ),
    limit=5,
    score_threshold=0.7
)

for hit in results:
    print(f"Score: {hit.score}")
    print(f"Plan: {hit.payload['metadata']['focus_areas']}")
    print(f"Content Preview: {hit.payload['content'][:200]}...")
```

---

## Nächste Schritte

1. **Mehr Templates erstellen:** Mind. 20-30 hochwertige Trainingspläne
   - Alle Positionen abdecken
   - Verschiedene Trainingsfrequenzen (2x, 3x, 4x, 5x)
   - Verschiedene Fokus-Kombinationen

2. **Mehr Regeln definieren:** 10-15 wichtige Regeln
   - Post-Match Recovery
   - Pre-Match Tapering
   - Injury Rehab (verschiedene Verletzungstypen)
   - Übertraining Prevention
   - Altersgruppen-spezifische Anpassungen (U15, U19, U23, Senioren)

3. **Review durch Sportwissenschaftler:**
   - Validierung der Trainingspläne
   - Wissenschaftliche Fundierung prüfen
   - Best Practices integrieren
