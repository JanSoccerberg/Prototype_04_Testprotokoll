"""
Soccerberg AI Training Plan Optimizer
Streamlit App zum Testen und Optimieren von AI Prompts
"""

import os
import streamlit as st
from dotenv import load_dotenv
from datetime import datetime
import time

# Imports aus src/
from src.agents.gemini_agent import GeminiAgent
from src.agents.openai_agent import OpenAIAgent
from src.utils.prompt_builder import build_user_prompt, format_profile_display
from src.utils.file_manager import load_yaml_file, save_config_yaml, save_result_json

# =====================================================================
# PAGE CONFIG
# =====================================================================

st.set_page_config(
    page_title="Soccerberg AI Optimizer",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================================
# ENVIRONMENT & API KEYS
# =====================================================================

load_dotenv()

GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# API Key Validation
if not GOOGLE_API_KEY and not OPENAI_API_KEY:
    st.error("⚠️ API Keys fehlen!")
    st.info("""
    **Bitte füge deine API Keys hinzu:**

    1. Kopiere `.env.example` zu `.env`
    2. Füge `GOOGLE_API_KEY` hinzu (https://makersuite.google.com/app/apikey)
    3. Füge `OPENAI_API_KEY` hinzu (https://platform.openai.com/api-keys)
    4. Restart die App

    Mehr Info im README.md
    """)
    st.stop()

# =====================================================================
# LOAD PROMPTS & EXAMPLES FROM YAML
# =====================================================================

@st.cache_data
def load_prompts_and_examples():
    """Lädt System Prompts und Voice Examples aus YAML Files"""
    system_prompts = load_yaml_file('prompts/system_prompts.yaml')
    voice_examples = load_yaml_file('prompts/voice_examples.yaml')
    return system_prompts, voice_examples

system_prompts, voice_examples = load_prompts_and_examples()

# =====================================================================
# CONSTANTS & PRESETS
# =====================================================================

# Profile Presets
PROFILE_PRESETS = {
    'custom': {
        'name': 'Custom',
        'data': None  # Kein Auto-Fill
    },
    'beginner_teen': {
        'name': 'Beginner Teen',
        'data': {
            'age': 14,
            'position': 'Mittelfeld',
            'experience': 'Anfänger (1 Jahr)',
            'time_per_week': '3x pro Woche (je 60min)',
            'goals': 'Ballkontrolle verbessern',
            'weaknesses': 'Schwacher linker Fuß'
        }
    },
    'advanced_striker': {
        'name': 'Advanced Striker',
        'data': {
            'age': 22,
            'position': 'Stürmer',
            'experience': 'Fortgeschritten (10+ Jahre)',
            'time_per_week': '5x pro Woche (je 90min)',
            'goals': 'Geschwindigkeit und Abschlussstärke',
            'weaknesses': 'Kopfballspiel'
        }
    },
    'hobby_defender': {
        'name': 'Hobby Defender',
        'data': {
            'age': 28,
            'position': 'Innenverteidiger',
            'experience': 'Hobbyspieler (5 Jahre)',
            'time_per_week': '2x pro Woche (je 45min)',
            'goals': 'Fitness halten',
            'weaknesses': 'Ausdauer'
        }
    }
}

# Model Configurations
MODEL_CONFIGS = {
    'gemini-1.5-pro': {
        'name': 'Gemini 1.5 Pro',
        'agent_class': GeminiAgent,
        'requires_key': 'GOOGLE_API_KEY'
    },
    'gemini-1.5-flash': {
        'name': 'Gemini 1.5 Flash',
        'agent_class': GeminiAgent,
        'requires_key': 'GOOGLE_API_KEY'
    },
    'gpt-4o': {
        'name': 'GPT-4o',
        'agent_class': OpenAIAgent,
        'requires_key': 'OPENAI_API_KEY'
    },
    'gpt-4-turbo-preview': {
        'name': 'GPT-4 Turbo',
        'agent_class': OpenAIAgent,
        'requires_key': 'OPENAI_API_KEY'
    }
}

# =====================================================================
# SESSION STATE INITIALIZATION
# =====================================================================

def init_session_state():
    """Initialisiert alle Session State Variablen"""

    # Profile Fields
    if 'profile_age' not in st.session_state:
        st.session_state.profile_age = 17
    if 'profile_position' not in st.session_state:
        st.session_state.profile_position = ''
    if 'profile_experience' not in st.session_state:
        st.session_state.profile_experience = ''
    if 'profile_time_per_week' not in st.session_state:
        st.session_state.profile_time_per_week = ''
    if 'profile_goals' not in st.session_state:
        st.session_state.profile_goals = ''
    if 'profile_weaknesses' not in st.session_state:
        st.session_state.profile_weaknesses = ''

    # Preset Selections (current & previous for change detection)
    if 'selected_profile_preset' not in st.session_state:
        st.session_state.selected_profile_preset = 'custom'
    if 'prev_profile_preset' not in st.session_state:
        st.session_state.prev_profile_preset = 'custom'

    if 'selected_voice_example' not in st.session_state:
        st.session_state.selected_voice_example = 'custom'
    if 'prev_voice_example' not in st.session_state:
        st.session_state.prev_voice_example = 'custom'

    if 'selected_prompt_template' not in st.session_state:
        st.session_state.selected_prompt_template = 'v1_basic'
    if 'prev_prompt_template' not in st.session_state:
        st.session_state.prev_prompt_template = 'v1_basic'

    # Inputs
    if 'voice_input_text' not in st.session_state:
        st.session_state.voice_input_text = ''
    if 'system_prompt_text' not in st.session_state:
        # Default: V1 Basic Coach
        st.session_state.system_prompt_text = system_prompts['v1_basic']['prompt']
    if 'include_profile_data' not in st.session_state:
        st.session_state.include_profile_data = True

    # Settings
    if 'temperature' not in st.session_state:
        st.session_state.temperature = 0.7
    if 'max_tokens' not in st.session_state:
        st.session_state.max_tokens = 2048

    # Results & History
    if 'current_result' not in st.session_state:
        st.session_state.current_result = None
    if 'comparison_results' not in st.session_state:
        st.session_state.comparison_results = None
    if 'results_history' not in st.session_state:
        st.session_state.results_history = []

    # UI State
    if 'show_comparison_modal' not in st.session_state:
        st.session_state.show_comparison_modal = False

init_session_state()

# =====================================================================
# HELPER FUNCTIONS
# =====================================================================

def get_agent(model_key: str, temperature: float, max_tokens: int):
    """Erstellt Agent Instance basierend auf Model Key"""
    config = MODEL_CONFIGS[model_key]

    # Check ob API Key vorhanden
    if config['requires_key'] == 'GOOGLE_API_KEY':
        api_key = GOOGLE_API_KEY
    else:
        api_key = OPENAI_API_KEY

    if not api_key:
        raise ValueError(f"API Key für {config['name']} fehlt!")

    # Erstelle Agent
    agent = config['agent_class'](
        model_name=model_key,
        api_key=api_key,
        temperature=temperature,
        max_tokens=max_tokens
    )

    return agent


def add_to_history(result: dict, config: dict):
    """Fügt Result zur History hinzu (max 10 items)"""
    history_item = {
        'content': result['content'],
        'duration': result['duration'],
        'model_used': result['model'],
        'tokens_used': result['tokens_used'],
        'timestamp': datetime.now().isoformat(),
        'config': config  # Speichere komplette Config für Load-Funktion
    }

    # Insert at beginning (newest first)
    st.session_state.results_history.insert(0, history_item)

    # Keep max 10
    if len(st.session_state.results_history) > 10:
        st.session_state.results_history = st.session_state.results_history[:10]


def load_from_history(index: int):
    """Lädt Konfiguration aus History Item"""
    item = st.session_state.results_history[index]
    config = item['config']

    # Update all session state fields
    st.session_state.profile_age = config['profile']['age']
    st.session_state.profile_position = config['profile']['position']
    st.session_state.profile_experience = config['profile']['experience']
    st.session_state.profile_time_per_week = config['profile']['time_per_week']
    st.session_state.profile_goals = config['profile']['goals']
    st.session_state.profile_weaknesses = config['profile']['weaknesses']

    st.session_state.voice_input_text = config['voice_input']
    st.session_state.system_prompt_text = config['system_prompt']
    st.session_state.include_profile_data = config['include_profile_data']
    st.session_state.temperature = config['temperature']
    st.session_state.max_tokens = config['max_tokens']

    # Reset presets to 'custom'
    st.session_state.selected_profile_preset = 'custom'
    st.session_state.selected_voice_example = 'custom'

    # Find matching prompt template (if exists)
    for key, prompt_config in system_prompts.items():
        if prompt_config['prompt'] == config['system_prompt']:
            st.session_state.selected_prompt_template = key
            break

    st.toast('ℹ️ Konfiguration aus History geladen')

# =====================================================================
# HEADER
# =====================================================================

st.title("⚽ Soccerberg AI Training Plan Optimizer")
st.caption("Teste und optimiere AI Prompts in Echtzeit")
st.divider()

# =====================================================================
# SIDEBAR
# =====================================================================

with st.sidebar:
    st.header("🤖 AI Model")

    # Model Selection
    selected_model = st.selectbox(
        "Choose Model",
        options=list(MODEL_CONFIGS.keys()),
        format_func=lambda x: MODEL_CONFIGS[x]['name'],
        index=0  # Gemini 1.5 Pro default
    )

    st.divider()

    st.subheader("⚙️ Settings")

    # Temperature Slider
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        key='temperature'
    )

    # Max Tokens
    max_tokens = st.number_input(
        "Max Tokens",
        min_value=500,
        max_value=4000,
        value=2048,
        step=100,
        key='max_tokens'
    )

    st.divider()

    # History
    st.subheader("📜 History")

    if not st.session_state.results_history:
        st.caption("Noch keine Tests")
    else:
        for i, item in enumerate(st.session_state.results_history):
            with st.expander(f"Test #{len(st.session_state.results_history) - i}", expanded=False):
                st.write(f"**Model:** {item['model_used']}")
                st.write(f"**Zeit:** {item['duration']:.2f}s")
                st.write(f"**Timestamp:** {item['timestamp'][:19]}")

                if st.button(f'Laden', key=f'load_history_{i}'):
                    load_from_history(i)
                    st.rerun()

# =====================================================================
# MAIN AREA - 3 COLUMNS
# =====================================================================

col1, col2, col3 = st.columns([1, 1, 1])

# -------------------------
# COLUMN 1: Profile
# -------------------------
with col1:
    st.subheader("👤 User Profile")

    # Profile Preset Dropdown
    current_profile_preset = st.selectbox(
        'Quick Load Profile',
        options=list(PROFILE_PRESETS.keys()),
        format_func=lambda x: PROFILE_PRESETS[x]['name'],
        key='selected_profile_preset'
    )

    # Auto-Fill Logic (Preset Change Detection)
    if current_profile_preset != st.session_state.prev_profile_preset:
        if current_profile_preset != 'custom':
            preset_data = PROFILE_PRESETS[current_profile_preset]['data']
            st.session_state.profile_age = preset_data['age']
            st.session_state.profile_position = preset_data['position']
            st.session_state.profile_experience = preset_data['experience']
            st.session_state.profile_time_per_week = preset_data['time_per_week']
            st.session_state.profile_goals = preset_data['goals']
            st.session_state.profile_weaknesses = preset_data['weaknesses']
        st.session_state.prev_profile_preset = current_profile_preset

    # Profile Input Fields (all editable)
    age = st.number_input(
        'Alter',
        min_value=10,
        max_value=40,
        key='profile_age'
    )

    position = st.text_input(
        'Position',
        key='profile_position',
        placeholder='z.B. Mittelfeld, Stürmer...'
    )

    experience = st.text_input(
        'Erfahrung',
        key='profile_experience',
        placeholder='z.B. Anfänger (1 Jahr)...'
    )

    time_per_week = st.text_input(
        'Zeit pro Woche',
        key='profile_time_per_week',
        placeholder='z.B. 3x pro Woche (je 60min)'
    )

    goals = st.text_area(
        'Ziele',
        key='profile_goals',
        height=80,
        placeholder='z.B. Ballkontrolle verbessern...'
    )

    weaknesses = st.text_area(
        'Schwächen',
        key='profile_weaknesses',
        height=80,
        placeholder='z.B. Schwacher linker Fuß...'
    )

# -------------------------
# COLUMN 2: Voice Agent Output
# -------------------------
with col2:
    st.subheader("🎤 Voice Agent Output")
    st.caption("JSON Output vom ElevenLabs Voice Agent")

    # Voice Example Dropdown
    current_voice_example = st.selectbox(
        'Load Example',
        options=['custom'] + list(voice_examples.keys()),
        format_func=lambda x: voice_examples[x]['name'] if x != 'custom' else 'Custom',
        key='selected_voice_example'
    )

    # Auto-Fill Logic
    if current_voice_example != st.session_state.prev_voice_example:
        if current_voice_example != 'custom':
            st.session_state.voice_input_text = voice_examples[current_voice_example]['json']
        st.session_state.prev_voice_example = current_voice_example

    # Voice Agent Output Text Area
    voice_text = st.text_area(
        'Voice Agent Output (JSON)',
        key='voice_input_text',
        height=200,
        placeholder='{"fitness_feel": "7", "environment": "[\\"Gym\\",\\"Field\\"]", ...}'
    )

    # Include Profile Checkbox
    include_profile = st.checkbox(
        'Include Profile Data in Prompt',
        key='include_profile_data',
        help='Fügt Profil-Daten zusätzlich zum Voice Input hinzu'
    )

# -------------------------
# COLUMN 3: System Prompt
# -------------------------
with col3:
    st.subheader("💬 System Prompt")

    # Prompt Template Dropdown
    current_prompt_template = st.selectbox(
        'Load Prompt Template',
        options=list(system_prompts.keys()),
        format_func=lambda x: system_prompts[x]['name'],
        key='selected_prompt_template'
    )

    # Auto-Fill Logic
    if current_prompt_template != st.session_state.prev_prompt_template:
        st.session_state.system_prompt_text = system_prompts[current_prompt_template]['prompt']
        st.session_state.prev_prompt_template = current_prompt_template

    # System Prompt Text Area (large)
    system_prompt_text = st.text_area(
        'System Prompt',
        key='system_prompt_text',
        height=400,
        placeholder='System-Anweisungen für die AI...'
    )

# =====================================================================
# PREVIEW BLOCK
# =====================================================================

st.divider()
st.subheader("📝 Generated User Prompt (Preview)")

# Build preview prompt
preview_profile = {
    'age': st.session_state.profile_age,
    'position': st.session_state.profile_position,
    'experience': st.session_state.profile_experience,
    'time_per_week': st.session_state.profile_time_per_week,
    'goals': st.session_state.profile_goals,
    'weaknesses': st.session_state.profile_weaknesses
}

preview_prompt = build_user_prompt(
    profile=preview_profile,
    voice_input=st.session_state.voice_input_text,
    include_profile_data=st.session_state.include_profile_data
)

st.code(preview_prompt, language='text')

# =====================================================================
# ACTION BUTTONS
# =====================================================================

st.divider()

button_col1, button_col2, button_col3 = st.columns([2, 2, 2])

with button_col1:
    generate_clicked = st.button('🚀 Generate Training Plan', type='primary', use_container_width=True)

with button_col2:
    compare_clicked = st.button('⚖️ Compare 2 Models', use_container_width=True)

with button_col3:
    save_config_clicked = st.button('💾 Save Configuration', use_container_width=True)

# =====================================================================
# GENERATE BUTTON LOGIC
# =====================================================================

if generate_clicked:
    try:
        # Get agent
        agent = get_agent(selected_model, st.session_state.temperature, st.session_state.max_tokens)

        # Build prompts
        user_prompt = build_user_prompt(
            profile=preview_profile,
            voice_input=st.session_state.voice_input_text,
            include_profile_data=st.session_state.include_profile_data
        )

        # Generate with spinner
        with st.spinner(f'🤖 Generating with {MODEL_CONFIGS[selected_model]["name"]}...'):
            result = agent.generate(st.session_state.system_prompt_text, user_prompt)

        # Store result
        st.session_state.current_result = result

        # Add to history
        config = {
            'profile': preview_profile,
            'voice_input': st.session_state.voice_input_text,
            'system_prompt': st.session_state.system_prompt_text,
            'include_profile_data': st.session_state.include_profile_data,
            'temperature': st.session_state.temperature,
            'max_tokens': st.session_state.max_tokens,
            'model': selected_model
        }
        add_to_history(result, config)

        st.rerun()

    except Exception as e:
        st.error(f"❌ Generation failed: {str(e)}")

# =====================================================================
# SAVE CONFIG BUTTON LOGIC
# =====================================================================

if save_config_clicked:
    config = {
        'profile': {
            'age': st.session_state.profile_age,
            'position': st.session_state.profile_position,
            'experience': st.session_state.profile_experience,
            'time_per_week': st.session_state.profile_time_per_week,
            'goals': st.session_state.profile_goals,
            'weaknesses': st.session_state.profile_weaknesses
        },
        'voice_input': st.session_state.voice_input_text,
        'system_prompt': st.session_state.system_prompt_text,
        'model': selected_model,
        'temperature': st.session_state.temperature,
        'max_tokens': st.session_state.max_tokens,
        'include_profile_data': st.session_state.include_profile_data,
        'timestamp': datetime.now().isoformat()
    }

    try:
        filename = save_config_yaml(config)
        st.toast(f'✅ Configuration saved! {filename}', icon='✅')
    except PermissionError as e:
        st.error(f'❌ {str(e)}')
    except Exception as e:
        st.error(f'❌ Save failed: {str(e)}')

# =====================================================================
# COMPARE MODE
# =====================================================================

if compare_clicked:
    st.session_state.show_comparison_modal = True
    st.rerun()

if st.session_state.show_comparison_modal:
    st.divider()
    st.subheader("⚖️ Model Comparison")
    st.write("Select 2-3 models to compare:")

    # Model selection checkboxes
    compare_models = []

    compare_col1, compare_col2, compare_col3, compare_col4 = st.columns(4)

    with compare_col1:
        if st.checkbox('Gemini 1.5 Pro', value=True, key='compare_gemini_pro'):
            compare_models.append('gemini-1.5-pro')

    with compare_col2:
        if st.checkbox('GPT-4o', value=True, key='compare_gpt4o'):
            compare_models.append('gpt-4o')

    with compare_col3:
        if st.checkbox('Gemini 1.5 Flash', key='compare_gemini_flash'):
            compare_models.append('gemini-1.5-flash')

    with compare_col4:
        if st.checkbox('GPT-4 Turbo', key='compare_gpt4turbo'):
            compare_models.append('gpt-4-turbo-preview')

    compare_action_col1, compare_action_col2 = st.columns([1, 1])

    with compare_action_col1:
        if st.button('Run Comparison', type='primary', use_container_width=True):
            if len(compare_models) < 2:
                st.error("Bitte wähle mindestens 2 Models")
            else:
                # Run comparison
                results = []
                progress_box = st.empty()

                user_prompt = build_user_prompt(
                    profile=preview_profile,
                    voice_input=st.session_state.voice_input_text,
                    include_profile_data=st.session_state.include_profile_data
                )

                for i, model_key in enumerate(compare_models):
                    progress_box.info(f'Testing {MODEL_CONFIGS[model_key]["name"]}... ({i+1}/{len(compare_models)})')

                    try:
                        agent = get_agent(model_key, st.session_state.temperature, st.session_state.max_tokens)
                        result = agent.generate(st.session_state.system_prompt_text, user_prompt)
                        results.append(result)
                        progress_box.success(f'✅ {MODEL_CONFIGS[model_key]["name"]}: {result["duration"]:.2f}s')
                        time.sleep(0.3)
                    except Exception as e:
                        results.append({
                            'content': '',
                            'duration': 0,
                            'model': model_key,
                            'tokens_used': None,
                            'error': str(e)
                        })

                st.session_state.comparison_results = results
                st.session_state.show_comparison_modal = False
                st.rerun()

    with compare_action_col2:
        if st.button('Cancel', use_container_width=True):
            st.session_state.show_comparison_modal = False
            st.rerun()

# =====================================================================
# RESULTS DISPLAY
# =====================================================================

# Single Generation Result
if st.session_state.current_result:
    result = st.session_state.current_result

    st.divider()

    if result['error']:
        # Error state
        st.error(f"❌ Generation Failed")
        st.warning(f"**Reason:** {result['error']}")
        st.info(f"**Model:** {result['model']}")
    else:
        # Success state
        st.success(f"✅ Generated in {result['duration']:.2f}s")

        # Two columns: Plan + Metadata
        result_col1, result_col2 = st.columns([2, 1])

        with result_col1:
            st.subheader('📋 Generated Training Plan')
            st.markdown(result['content'])

        with result_col2:
            st.subheader('📊 Metadata')
            st.metric('Duration', f"{result['duration']:.2f}s")
            st.metric('Tokens', result['tokens_used'] or 'N/A')
            st.metric('Model', result['model'])

            st.divider()

            # Save as JSON
            if st.button('💾 Save as JSON', use_container_width=True):
                try:
                    filename = save_result_json(result)
                    st.toast(f'✅ Saved as {filename}')
                except Exception as e:
                    st.error(f'Save failed: {str(e)}')

# Comparison Results
if st.session_state.comparison_results:
    st.divider()
    st.subheader('⚖️ Model Comparison Results')

    results = st.session_state.comparison_results
    num_models = len(results)

    # Dynamic columns
    cols = st.columns(num_models)

    for i, (col, result) in enumerate(zip(cols, results)):
        with col:
            st.subheader(MODEL_CONFIGS[result['model']]['name'])

            if result['error']:
                st.error(f"❌ Error")
                st.caption(result['error'])
            else:
                st.metric('Duration', f"{result['duration']:.2f}s")
                st.metric('Tokens', result['tokens_used'] or 'N/A')

                with st.expander('View Output', expanded=False):
                    st.markdown(result['content'])
