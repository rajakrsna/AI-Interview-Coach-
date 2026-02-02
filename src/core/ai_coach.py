"""
Interview Coach AI - AI Coaching Engine

OpenAI-powered interview coaching and response generation.
Author: Krishna M.R
"""

from typing import Dict, Any, Optional
from pathlib import Path
import openai
from loguru import logger

from src.config import get_openai_api_key


class AICoach:
    """Handles AI-powered interview coaching using OpenAI services."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        
        # Initialize OpenAI client
        try:
            api_key = get_openai_api_key()
            self.client = openai.OpenAI(api_key=api_key)
            logger.info("OpenAI client initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize OpenAI client: {e}")
            raise
    
    def transcribe_audio(self, audio_file_path: str) -> str:
        """
        Transcribe audio file using OpenAI Whisper.
        
        Args:
            audio_file_path: Path to the audio file
            
        Returns:
            Transcribed text
            
        Raises:
            Exception: If transcription fails
        """
        try:
            audio_path = Path(audio_file_path)
            
            if not audio_path.exists():
                raise FileNotFoundError(f"Audio file not found: {audio_file_path}")
            
            logger.info(f"Starting transcription of {audio_file_path}")
            
            with open(audio_path, "rb") as audio_file:
                response = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    response_format="text"
                )
            
            transcription = response.strip()
            logger.info(f"Transcription completed: {len(transcription)} characters")
            
            return transcription
            
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            raise Exception(f"Failed to transcribe audio: {str(e)}")
    
    def generate_quick_coaching(
        self, 
        question_text: str, 
        job_role: str, 
        model: str = None
    ) -> str:
        """
        Generate quick coaching tip for the interview question.
        
        Args:
            question_text: Transcribed interview question
            job_role: Target job role/position
            model: OpenAI model to use
            
        Returns:
            Quick coaching response
        """
        try:
            if not model:
                model = self.config["default_model"]
            
            system_prompt = self._build_system_prompt(job_role)
            user_prompt = f"""
            Interview Question: "{question_text}"
            
            {self.config['quick_coaching_instruction']}
            """
            
            logger.debug(f"Generating quick coaching with model: {model}")
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=self.config["response_temperature_quick"],
                max_tokens=100
            )
            
            coaching = response.choices[0].message.content.strip()
            logger.info("Quick coaching generated successfully")
            
            return coaching
            
        except Exception as e:
            logger.error(f"Quick coaching generation failed: {e}")
            return f"Error generating coaching: {str(e)}"
    
    def generate_detailed_coaching(
        self, 
        question_text: str, 
        job_role: str, 
        model: str = None
    ) -> str:
        """
        Generate detailed coaching and example response.
        
        Args:
            question_text: Transcribed interview question
            job_role: Target job role/position
            model: OpenAI model to use
            
        Returns:
            Detailed coaching response
        """
        try:
            if not model:
                model = self.config["default_model"]
            
            system_prompt = self._build_system_prompt(job_role)
            user_prompt = f"""
            Interview Question: "{question_text}"
            
            {self.config['detailed_coaching_instruction']}
            """
            
            logger.debug(f"Generating detailed coaching with model: {model}")
            
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=self.config["response_temperature_detailed"],
                max_tokens=300
            )
            
            coaching = response.choices[0].message.content.strip()
            logger.info("Detailed coaching generated successfully")
            
            return coaching
            
        except Exception as e:
            logger.error(f"Detailed coaching generation failed: {e}")
            return f"Error generating detailed coaching: {str(e)}"
    
    def _build_system_prompt(self, job_role: str) -> str:
        """
        Build system prompt for the AI coach.
        
        Args:
            job_role: Target job role/position
            
        Returns:
            Complete system prompt
        """
        return f"{self.config['system_prompt_prefix']} {job_role} {self.config['system_prompt_suffix']}"
    
    def validate_api_connection(self) -> bool:
        """
        Validate OpenAI API connection.
        
        Returns:
            True if connection is working
        """
        try:
            # Test with a simple completion
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Test connection"}],
                max_tokens=5
            )
            
            logger.info("OpenAI API connection validated")
            return True
            
        except Exception as e:
            logger.error(f"OpenAI API validation failed: {e}")
            return False
    
    def get_available_models(self) -> list:
        """
        Get list of available OpenAI models.
        
        Returns:
            List of model names
        """
        try:
            models = self.client.models.list()
            model_names = [model.id for model in models.data if "gpt" in model.id]
            return sorted(model_names)
            
        except Exception as e:
            logger.error(f"Failed to get available models: {e}")
            return self.config["available_models"]