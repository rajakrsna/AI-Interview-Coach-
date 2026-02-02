"""
Interview Coach AI - Configuration Management

Centralized configuration for the application.
Author: Krishna M.R
"""

import os
from typing import Dict, Any, List
from pathlib import Path


# Application Settings
APP_NAME = "Interview Coach AI"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Krishna M.R"
APP_EMAIL = "rajakrishgo@outlook.com"

# UI Configuration
UI_THEME = "DarkBlue3"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700
FONT_FAMILY = ("Helvetica", 11)
TITLE_FONT = ("Helvetica", 14, "bold")

# Audio Configuration
AUDIO_OUTPUT_FILE = "practice_recording.wav"
AUDIO_SAMPLE_RATE = 48000
AUDIO_CHANNELS = 1
AUDIO_DTYPE = "float32"

# AI Model Configuration
AVAILABLE_MODELS: List[str] = [
    "gpt-4o-mini",
    "gpt-4o", 
    "gpt-4-turbo",
    "gpt-3.5-turbo"
]
DEFAULT_MODEL = AVAILABLE_MODELS[0]

# Response Configuration
QUICK_RESPONSE_MAX_WORDS = 50
DETAILED_RESPONSE_MAX_WORDS = 150
RESPONSE_TEMPERATURE_QUICK = 0.0
RESPONSE_TEMPERATURE_DETAILED = 0.7

# Default Practice Settings
DEFAULT_JOB_ROLE = "Software Developer"
DEFAULT_EXPERIENCE_LEVEL = "Mid-level"

# File Paths
PROJECT_ROOT = Path(__file__).parent.parent
ENV_FILE = PROJECT_ROOT / ".env"
LOGS_DIR = PROJECT_ROOT / "logs"

# System Prompts
SYSTEM_PROMPT_PREFIX = "You are an interview coach helping someone practice for a"
SYSTEM_PROMPT_SUFFIX = """position interview.

You will receive a transcription of a practice interview question. The transcription may not be perfect.
Your job is to:
1. Understand the question being asked
2. Provide helpful coaching and example responses
3. Focus on interview best practices and professional communication

Remember: This is for practice and skill development only."""

QUICK_COACHING_INSTRUCTION = f"Provide a concise coaching tip or key point in no more than {QUICK_RESPONSE_MAX_WORDS} words."

DETAILED_COACHING_INSTRUCTION = f"""Provide a comprehensive example response and coaching advice. 
Structure your response with:
1. A brief analysis of what the question is testing
2. An example answer approach
3. Key tips for improvement

Keep your response under {DETAILED_RESPONSE_MAX_WORDS} words."""


def get_app_config() -> Dict[str, Any]:
    """
    Get complete application configuration.
    
    Returns:
        Dictionary containing all configuration values
    """
    return {
        # App Info
        "app_name": APP_NAME,
        "app_version": APP_VERSION,
        "app_author": APP_AUTHOR,
        "app_email": APP_EMAIL,
        
        # UI Settings
        "ui_theme": UI_THEME,
        "window_width": WINDOW_WIDTH,
        "window_height": WINDOW_HEIGHT,
        "font_family": FONT_FAMILY,
        "title_font": TITLE_FONT,
        
        # Audio Settings
        "audio_output_file": AUDIO_OUTPUT_FILE,
        "audio_sample_rate": AUDIO_SAMPLE_RATE,
        "audio_channels": AUDIO_CHANNELS,
        "audio_dtype": AUDIO_DTYPE,
        
        # AI Settings
        "available_models": AVAILABLE_MODELS,
        "default_model": DEFAULT_MODEL,
        "quick_response_max_words": QUICK_RESPONSE_MAX_WORDS,
        "detailed_response_max_words": DETAILED_RESPONSE_MAX_WORDS,
        "response_temperature_quick": RESPONSE_TEMPERATURE_QUICK,
        "response_temperature_detailed": RESPONSE_TEMPERATURE_DETAILED,
        
        # Practice Settings
        "default_job_role": DEFAULT_JOB_ROLE,
        "default_experience_level": DEFAULT_EXPERIENCE_LEVEL,
        
        # System Prompts
        "system_prompt_prefix": SYSTEM_PROMPT_PREFIX,
        "system_prompt_suffix": SYSTEM_PROMPT_SUFFIX,
        "quick_coaching_instruction": QUICK_COACHING_INSTRUCTION,
        "detailed_coaching_instruction": DETAILED_COACHING_INSTRUCTION,
        
        # Paths
        "project_root": PROJECT_ROOT,
        "env_file": ENV_FILE,
        "logs_dir": LOGS_DIR,
    }


def get_openai_api_key() -> str:
    """
    Get OpenAI API key from environment variables.
    
    Returns:
        API key string
        
    Raises:
        ValueError: If API key is not found
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OpenAI API key not found. Please set OPENAI_API_KEY in your .env file or enter it in the GUI."
        )
    return api_key


def set_openai_api_key(api_key: str) -> None:
    """
    Set OpenAI API key in environment variables.
    
    Args:
        api_key: The API key to set
    """
    os.environ["OPENAI_API_KEY"] = api_key


def validate_configuration() -> bool:
    """
    Validate that all required configuration is present.
    
    Returns:
        True if configuration is valid
        
    Raises:
        ValueError: If configuration is invalid
    """
    try:
        get_openai_api_key()
        return True
    except ValueError as e:
        raise ValueError(f"Configuration validation failed: {e}")