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
from src.utils.file_manager import (
    load_yaml_file, save_config_yaml, save_result_json,
    load_custom_data, add_custom_prompt, delete_custom_prompt, update_custom_prompt,
    add_custom_profile, delete_custom_profile, update_custom_profile,
    add_custom_voice_output, delete_custom_voice_output, update_custom_voice_output,
    delete_default_prompt, delete_default_voice_output
)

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
    custom_data = load_custom_data()
    return system_prompts, voice_examples, custom_data

system_prompts, voice_examples, custom_data = load_prompts_and_examples()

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

# Merge custom data with defaults (nach PROFILE_PRESETS Definition)
all_prompts = {**system_prompts, **custom_data.get('custom_prompts', {})}
all_voice_examples = {**voice_examples, **custom_data.get('custom_voice_outputs', {})}
all_profiles = {**PROFILE_PRESETS, **custom_data.get('custom_profiles', {})}

# Model Configurations
MODEL_CONFIGS = {
    'gemini-2.5-flash': {
        'name': 'Gemini 2.5 Flash',
        'agent_class': GeminiAgent,
        'requires_key': 'GOOGLE_API_KEY'
    },
    'gemini-2.0-flash-exp': {
        'name': 'Gemini 2.0 Flash Experimental',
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
    if 'show_manage_modal' not in st.session_state:
        st.session_state.show_manage_modal = False

    # Edit Mode State
    if 'editing_mode' not in st.session_state:
        st.session_state.editing_mode = False
    if 'editing_item_key' not in st.session_state:
        st.session_state.editing_item_key = None
    if 'editing_item_type' not in st.session_state:
        st.session_state.editing_item_type = None  # 'prompt', 'profile', 'voice'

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
        index=0  # Gemini 2.5 Flash default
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
        options=list(all_profiles.keys()),
        format_func=lambda x: all_profiles[x]['name'],
        key='selected_profile_preset'
    )

    # Auto-Fill Logic (Preset Change Detection)
    if current_profile_preset != st.session_state.prev_profile_preset:
        if current_profile_preset != 'custom':
            preset_data = all_profiles[current_profile_preset]['data']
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
        options=['custom'] + list(all_voice_examples.keys()),
        format_func=lambda x: all_voice_examples[x]['name'] if x != 'custom' else 'Custom',
        key='selected_voice_example'
    )

    # Auto-Fill Logic
    if current_voice_example != st.session_state.prev_voice_example:
        if current_voice_example != 'custom':
            st.session_state.voice_input_text = all_voice_examples[current_voice_example]['json']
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
        options=list(all_prompts.keys()),
        format_func=lambda x: all_prompts[x]['name'],
        key='selected_prompt_template'
    )

    # Auto-Fill Logic
    if current_prompt_template != st.session_state.prev_prompt_template:
        st.session_state.system_prompt_text = all_prompts[current_prompt_template]['prompt']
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

button_col1, button_col2, button_col3, button_col4 = st.columns([2, 2, 2, 2])

with button_col1:
    generate_clicked = st.button('🚀 Generate Training Plan', type='primary', use_container_width=True)

with button_col2:
    compare_clicked = st.button('⚖️ Compare 2 Models', use_container_width=True)

with button_col3:
    save_config_clicked = st.button('💾 Save Configuration', use_container_width=True)

with button_col4:
    manage_custom_clicked = st.button('⚙️ Manage Custom Items', use_container_width=True)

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
        if st.checkbox('Gemini 2.5 Flash', value=True, key='compare_gemini_25_flash'):
            compare_models.append('gemini-2.5-flash')

    with compare_col2:
        if st.checkbox('GPT-4o', value=True, key='compare_gpt4o'):
            compare_models.append('gpt-4o')

    with compare_col3:
        if st.checkbox('Gemini 2.0 Flash Exp', key='compare_gemini_20_flash'):
            compare_models.append('gemini-2.0-flash-exp')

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
# MANAGE CUSTOM ITEMS MODE
# =====================================================================

if manage_custom_clicked:
    st.session_state.show_manage_modal = True
    st.rerun()

if st.session_state.show_manage_modal:
    st.divider()
    st.subheader("⚙️ Manage Custom Items")

    tab1, tab2, tab3 = st.tabs(["📝 Custom Prompts", "👤 Custom Profiles", "🎤 Custom Voice Outputs"])

    # ========== TAB 1: Custom Prompts ==========
    with tab1:
        # Check if we're editing a prompt
        is_editing_prompt = st.session_state.editing_mode and st.session_state.editing_item_type == 'prompt'

        if is_editing_prompt:
            st.write("**✏️ Edit Custom Prompt**")
            # Load existing data
            existing_data = custom_data.get('custom_prompts', {}).get(st.session_state.editing_item_key, {})
            default_key = st.session_state.editing_item_key
            default_name = existing_data.get('name', '')
            default_text = existing_data.get('prompt', '')
        else:
            st.write("**➕ Create New Custom Prompt**")
            default_key = ''
            default_name = ''
            default_text = ''

        new_prompt_col1, new_prompt_col2 = st.columns([1, 3])

        with new_prompt_col1:
            new_prompt_key = st.text_input("Prompt ID (Key)", key='new_prompt_key', value=default_key, placeholder='my_custom_prompt')
            new_prompt_name = st.text_input("Display Name", key='new_prompt_name', value=default_name, placeholder='My Custom Prompt')

        with new_prompt_col2:
            new_prompt_text = st.text_area("Prompt Text", key='new_prompt_text', value=default_text, height=150, placeholder='Du bist ein...')

        # Action buttons
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if is_editing_prompt:
                if st.button("💾 Save Changes", type='primary', use_container_width=True):
                    if new_prompt_key and new_prompt_name and new_prompt_text:
                        try:
                            update_custom_prompt(st.session_state.editing_item_key, new_prompt_key, new_prompt_name, new_prompt_text)
                            st.success(f"✅ Prompt '{new_prompt_name}' aktualisiert!")
                            st.session_state.editing_mode = False
                            st.session_state.editing_item_key = None
                            st.session_state.editing_item_type = None
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte alle Felder ausfüllen")
            else:
                if st.button("➕ Add Custom Prompt", type='primary', use_container_width=True):
                    if new_prompt_key and new_prompt_name and new_prompt_text:
                        try:
                            add_custom_prompt(new_prompt_key, new_prompt_name, new_prompt_text)
                            st.success(f"✅ Prompt '{new_prompt_name}' hinzugefügt!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte alle Felder ausfüllen")

        with btn_col2:
            if is_editing_prompt:
                if st.button("❌ Cancel", use_container_width=True):
                    st.session_state.editing_mode = False
                    st.session_state.editing_item_key = None
                    st.session_state.editing_item_type = None
                    st.rerun()

        st.divider()
        st.write("**Existing Prompts**")

        # Custom Prompts
        custom_prompts = custom_data.get('custom_prompts', {})
        if custom_prompts:
            st.write("*Custom Prompts:*")
            for key, prompt_data in custom_prompts.items():
                with st.expander(f"🔵 {prompt_data['name']} ({key})"):
                    st.code(prompt_data['prompt'][:200] + "..." if len(prompt_data['prompt']) > 200 else prompt_data['prompt'])

                    action_col1, action_col2 = st.columns(2)
                    with action_col1:
                        if st.button(f"✏️ Edit", key=f'edit_custom_prompt_{key}', use_container_width=True):
                            st.session_state.editing_mode = True
                            st.session_state.editing_item_key = key
                            st.session_state.editing_item_type = 'prompt'
                            st.rerun()
                    with action_col2:
                        if st.button(f"🗑️ Delete", key=f'delete_custom_prompt_{key}', use_container_width=True):
                            delete_custom_prompt(key)
                            st.success(f"✅ Prompt '{prompt_data['name']}' gelöscht!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()

        # Default Prompts
        st.write("*Default Prompts:*")
        for key, prompt_data in system_prompts.items():
            with st.expander(f"⚪ {prompt_data['name']} ({key})"):
                st.code(prompt_data['prompt'][:200] + "..." if len(prompt_data['prompt']) > 200 else prompt_data['prompt'])
                if st.button(f"🗑️ Delete Default", key=f'delete_default_prompt_{key}', use_container_width=True):
                    delete_default_prompt(key)
                    st.success(f"✅ Default Prompt '{prompt_data['name']}' gelöscht!")
                    st.cache_data.clear()
                    time.sleep(0.5)
                    st.rerun()

    # ========== TAB 2: Custom Profiles ==========
    with tab2:
        # Check if we're editing a profile
        is_editing_profile = st.session_state.editing_mode and st.session_state.editing_item_type == 'profile'

        if is_editing_profile:
            st.write("**✏️ Edit Custom Profile**")
            # Load existing data
            existing_data = custom_data.get('custom_profiles', {}).get(st.session_state.editing_item_key, {})
            default_key = st.session_state.editing_item_key
            default_name = existing_data.get('name', '')
            default_data = existing_data.get('data', {})
            default_age = default_data.get('age', 20)
            default_position = default_data.get('position', '')
            default_experience = default_data.get('experience', '')
            default_time = default_data.get('time_per_week', '')
            default_goals = default_data.get('goals', '')
            default_weaknesses = default_data.get('weaknesses', '')
        else:
            st.write("**➕ Create New Custom Profile**")
            default_key = ''
            default_name = ''
            default_age = 20
            default_position = ''
            default_experience = ''
            default_time = ''
            default_goals = ''
            default_weaknesses = ''

        profile_col1, profile_col2 = st.columns(2)

        with profile_col1:
            new_profile_key = st.text_input("Profile ID (Key)", key='new_profile_key', value=default_key, placeholder='my_profile')
            new_profile_name = st.text_input("Display Name", key='new_profile_name', value=default_name, placeholder='My Profile')
            new_profile_age = st.number_input("Alter", min_value=10, max_value=40, value=default_age, key='new_profile_age')
            new_profile_position = st.text_input("Position", key='new_profile_position', value=default_position, placeholder='Mittelfeld')
            new_profile_experience = st.text_input("Erfahrung", key='new_profile_experience', value=default_experience, placeholder='5 Jahre')

        with profile_col2:
            new_profile_time = st.text_input("Zeit pro Woche", key='new_profile_time', value=default_time, placeholder='3x pro Woche')
            new_profile_goals = st.text_area("Ziele", key='new_profile_goals', value=default_goals, height=80, placeholder='Ballkontrolle...')
            new_profile_weaknesses = st.text_area("Schwächen", key='new_profile_weaknesses', value=default_weaknesses, height=80, placeholder='Linker Fuß...')

        # Action buttons
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if is_editing_profile:
                if st.button("💾 Save Changes", type='primary', use_container_width=True, key='save_profile'):
                    if new_profile_key and new_profile_name:
                        try:
                            profile_data = {
                                'age': new_profile_age,
                                'position': new_profile_position,
                                'experience': new_profile_experience,
                                'time_per_week': new_profile_time,
                                'goals': new_profile_goals,
                                'weaknesses': new_profile_weaknesses
                            }
                            update_custom_profile(st.session_state.editing_item_key, new_profile_key, new_profile_name, profile_data)
                            st.success(f"✅ Profile '{new_profile_name}' aktualisiert!")
                            st.session_state.editing_mode = False
                            st.session_state.editing_item_key = None
                            st.session_state.editing_item_type = None
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte Key und Name ausfüllen")
            else:
                if st.button("➕ Add Custom Profile", type='primary', use_container_width=True, key='add_profile'):
                    if new_profile_key and new_profile_name:
                        try:
                            profile_data = {
                                'age': new_profile_age,
                                'position': new_profile_position,
                                'experience': new_profile_experience,
                                'time_per_week': new_profile_time,
                                'goals': new_profile_goals,
                                'weaknesses': new_profile_weaknesses
                            }
                            add_custom_profile(new_profile_key, new_profile_name, profile_data)
                            st.success(f"✅ Profile '{new_profile_name}' hinzugefügt!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte Key und Name ausfüllen")

        with btn_col2:
            if is_editing_profile:
                if st.button("❌ Cancel", use_container_width=True, key='cancel_profile'):
                    st.session_state.editing_mode = False
                    st.session_state.editing_item_key = None
                    st.session_state.editing_item_type = None
                    st.rerun()

        st.divider()
        st.write("**Existing Custom Profiles**")

        custom_profiles = custom_data.get('custom_profiles', {})
        if not custom_profiles:
            st.info("Keine Custom Profiles vorhanden")
        else:
            for key, profile_data in custom_profiles.items():
                with st.expander(f"{profile_data['name']} ({key})"):
                    st.write(f"**Alter:** {profile_data['data']['age']}")
                    st.write(f"**Position:** {profile_data['data']['position']}")
                    st.write(f"**Erfahrung:** {profile_data['data']['experience']}")

                    action_col1, action_col2 = st.columns(2)
                    with action_col1:
                        if st.button(f"✏️ Edit", key=f'edit_profile_{key}', use_container_width=True):
                            st.session_state.editing_mode = True
                            st.session_state.editing_item_key = key
                            st.session_state.editing_item_type = 'profile'
                            st.rerun()
                    with action_col2:
                        if st.button(f"🗑️ Delete", key=f'delete_profile_{key}', use_container_width=True):
                            delete_custom_profile(key)
                            st.success(f"✅ Profile '{profile_data['name']}' gelöscht!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()

    # ========== TAB 3: Custom Voice Outputs ==========
    with tab3:
        # Check if we're editing a voice output
        is_editing_voice = st.session_state.editing_mode and st.session_state.editing_item_type == 'voice'

        if is_editing_voice:
            st.write("**✏️ Edit Custom Voice Output**")
            # Load existing data
            existing_data = custom_data.get('custom_voice_outputs', {}).get(st.session_state.editing_item_key, {})
            default_key = st.session_state.editing_item_key
            default_name = existing_data.get('name', '')
            default_json = existing_data.get('json', '')
        else:
            st.write("**➕ Create New Custom Voice Output**")
            default_key = ''
            default_name = ''
            default_json = ''

        voice_col1, voice_col2 = st.columns([1, 2])

        with voice_col1:
            new_voice_key = st.text_input("Voice ID (Key)", key='new_voice_key', value=default_key, placeholder='my_voice')
            new_voice_name = st.text_input("Display Name", key='new_voice_name', value=default_name, placeholder='My Voice Output')

        with voice_col2:
            new_voice_json = st.text_area("JSON Output", key='new_voice_json', value=default_json, height=200, placeholder='{"fitness_feel": "7", ...}')

        # Action buttons
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if is_editing_voice:
                if st.button("💾 Save Changes", type='primary', use_container_width=True, key='save_voice'):
                    if new_voice_key and new_voice_name and new_voice_json:
                        try:
                            update_custom_voice_output(st.session_state.editing_item_key, new_voice_key, new_voice_name, new_voice_json)
                            st.success(f"✅ Voice Output '{new_voice_name}' aktualisiert!")
                            st.session_state.editing_mode = False
                            st.session_state.editing_item_key = None
                            st.session_state.editing_item_type = None
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte alle Felder ausfüllen")
            else:
                if st.button("➕ Add Custom Voice Output", type='primary', use_container_width=True, key='add_voice'):
                    if new_voice_key and new_voice_name and new_voice_json:
                        try:
                            add_custom_voice_output(new_voice_key, new_voice_name, new_voice_json)
                            st.success(f"✅ Voice Output '{new_voice_name}' hinzugefügt!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Fehler: {str(e)}")
                    else:
                        st.warning("⚠️ Bitte alle Felder ausfüllen")

        with btn_col2:
            if is_editing_voice:
                if st.button("❌ Cancel", use_container_width=True, key='cancel_voice'):
                    st.session_state.editing_mode = False
                    st.session_state.editing_item_key = None
                    st.session_state.editing_item_type = None
                    st.rerun()

        st.divider()
        st.write("**Existing Voice Outputs**")

        # Custom Voice Outputs
        custom_voices = custom_data.get('custom_voice_outputs', {})
        if custom_voices:
            st.write("*Custom Voice Outputs:*")
            for key, voice_data in custom_voices.items():
                with st.expander(f"🔵 {voice_data['name']} ({key})"):
                    st.code(voice_data['json'][:200] + "..." if len(voice_data['json']) > 200 else voice_data['json'])

                    action_col1, action_col2 = st.columns(2)
                    with action_col1:
                        if st.button(f"✏️ Edit", key=f'edit_voice_{key}', use_container_width=True):
                            st.session_state.editing_mode = True
                            st.session_state.editing_item_key = key
                            st.session_state.editing_item_type = 'voice'
                            st.rerun()
                    with action_col2:
                        if st.button(f"🗑️ Delete", key=f'delete_custom_voice_{key}', use_container_width=True):
                            delete_custom_voice_output(key)
                            st.success(f"✅ Voice Output '{voice_data['name']}' gelöscht!")
                            st.cache_data.clear()
                            time.sleep(0.5)
                            st.rerun()

        # Default Voice Outputs
        st.write("*Default Voice Outputs:*")
        for key, voice_data in voice_examples.items():
            with st.expander(f"⚪ {voice_data['name']} ({key})"):
                st.code(voice_data['json'][:200] + "..." if len(voice_data['json']) > 200 else voice_data['json'])
                if st.button(f"🗑️ Delete Default", key=f'delete_default_voice_{key}', use_container_width=True):
                    delete_default_voice_output(key)
                    st.success(f"✅ Default Voice Output '{voice_data['name']}' gelöscht!")
                    st.cache_data.clear()
                    time.sleep(0.5)
                    st.rerun()

    st.divider()
    if st.button('✖️ Close Manager', use_container_width=True):
        st.session_state.show_manage_modal = False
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
