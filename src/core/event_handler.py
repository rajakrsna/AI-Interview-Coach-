"""
Interview Coach AI - Event Handler

Central event handling for all application interactions using tkinter.
Author: Krishna M.R
"""

import threading
from typing import Dict, Any, Optional
from loguru import logger

from src.core.audio_processor import AudioProcessor
from src.core.ai_coach import AICoach


class ApplicationState:
    """Manages application state and components."""
    
    def __init__(self, config: Dict[str, Any], gui):
        self.config = config
        self.gui = gui
        self.audio_processor = AudioProcessor(config)
        
        # Try to initialize AI coach, but don't fail if API key is missing
        try:
            self.ai_coach = AICoach(config)
            self.ai_available = True
            logger.info("AI coach initialized successfully")
        except Exception as e:
            logger.warning(f"AI coach initialization failed: {e}")
            self.ai_coach = None
            self.ai_available = False
            
        self.is_recording = False
        self.has_recording = False
        
    def cleanup(self):
        """Clean up resources."""
        if self.audio_processor:
            self.audio_processor.cleanup()


class EventHandler:
    """Handles all application events."""
    
    def __init__(self, config: Dict[str, Any], gui):
        self.config = config
        self.gui = gui
        self.state = ApplicationState(config, gui)
        
        # Update GUI with AI status
        self.gui.update_ai_status(self.state.ai_available)
    
    def handle_event(self, event_type: str, values: Dict[str, Any]) -> None:
        """
        Handle application events.
        
        Args:
            event_type: Type of event ('record', 'analyze', etc.)
            values: Current form values
        """
        try:
            if event_type == 'record':
                self._handle_record_event(values)
            elif event_type == 'analyze':
                self._handle_analyze_event(values)
            elif event_type == 'connect_ai':
                self._handle_connect_ai_event(values)
            else:
                logger.warning(f"Unknown event type: {event_type}")
                
        except Exception as e:
            logger.error(f"Error handling event {event_type}: {e}")
            self.gui.show_error(f"Error: {str(e)}")
    
    def _handle_record_event(self, values: Dict[str, Any]) -> None:
        """Handle recording start/stop."""
        try:
            if not self.state.is_recording:
                # Start recording
                success = self.state.audio_processor.start_recording()
                if success:
                    self.state.is_recording = True
                    self.gui.update_record_button(True)
                    self.gui.update_status("Recording in progress...", "info")
                    logger.info("Recording started")
                else:
                    self.gui.update_status("Failed to start recording", "error")
            else:
                # Stop recording
                success = self.state.audio_processor.stop_recording()
                if success:
                    self.state.is_recording = False
                    self.state.has_recording = True
                    self.gui.update_record_button(False)
                    self.gui.update_status("Recording saved - ready to analyze", "success")
                    logger.info("Recording stopped")
                else:
                    self.gui.update_status("Failed to stop recording", "error")
                    
        except Exception as e:
            logger.error(f"Recording error: {e}")
            self.gui.update_status(f"Recording error: {str(e)}", "error")
    
    def _handle_analyze_event(self, values: Dict[str, Any]) -> None:
        """Handle analysis request."""
        try:
            if not self.state.has_recording:
                self.gui.update_status("No recording to analyze - please record first", "warning")
                return
            
            if not self.state.ai_available:
                self.gui.update_status("AI features not available - please set OpenAI API key in .env file", "error")
                self.gui.show_error("AI features require an OpenAI API key.\n\nPlease:\n1. Copy .env.example to .env\n2. Add your OpenAI API key\n3. Restart the application")
                return
            
            # Disable controls during processing
            self.gui.enable_controls(False)
            self.gui.update_status("Analyzing recording...", "info")
            
            # Get current settings
            model = values.get('model', self.config["default_model"])
            job_role = values.get('job_role', self.config["default_job_role"])
            
            # Start analysis in background thread
            analysis_thread = threading.Thread(
                target=self._analyze_recording_async,
                args=(model, job_role),
                daemon=True
            )
            analysis_thread.start()
            
        except Exception as e:
            logger.error(f"Analysis error: {e}")
            self.gui.update_status(f"Analysis error: {str(e)}", "error")
            self.gui.enable_controls(True)
    
    def _analyze_recording_async(self, model: str, job_role: str) -> None:
        """Perform analysis in background thread."""
        try:
            if not self.state.ai_available:
                self.gui.update_status("AI features not available", "error")
                self.gui.enable_controls(True)
                return
                
            # Transcribe audio
            transcription = self.state.ai_coach.transcribe_audio(self.config["audio_output_file"])
            
            if not transcription.strip():
                self.gui.update_status("No speech detected in recording", "warning")
                self.gui.enable_controls(True)
                return
            
            # Update transcription display
            self.gui.update_transcription(transcription)
            
            # Generate coaching responses
            self.gui.update_status("Generating coaching responses...", "info")
            
            quick_coaching = self.state.ai_coach.generate_quick_coaching(transcription, job_role, model)
            detailed_coaching = self.state.ai_coach.generate_detailed_coaching(transcription, job_role, model)
            
            # Update displays
            self.gui.update_quick_coaching(quick_coaching)
            self.gui.update_detailed_coaching(detailed_coaching)
            
            self.gui.update_status("Analysis complete!", "success")
            logger.info("Analysis completed successfully")
            
        except Exception as e:
            logger.error(f"Async analysis error: {e}")
            self.gui.update_status(f"Analysis failed: {str(e)}", "error")
            
        finally:
            self.gui.enable_controls(True)
    
    def _handle_connect_ai_event(self, values: Dict[str, Any]) -> None:
        """Handle AI connection with API key."""
        try:
            api_key = values.get('api_key', '').strip()
            
            if not api_key:
                self.gui.show_warning("Please enter your OpenAI API key")
                return
            
            if len(api_key) < 20:
                self.gui.show_warning("API key seems too short. Please check your key.")
                return
            
            self.gui.update_status("Connecting to OpenAI...", "info")
            
            # Try to initialize AI coach with the provided API key
            try:
                # Set the API key temporarily in environment
                import os
                os.environ['OPENAI_API_KEY'] = api_key
                
                # Re-initialize AI coach
                from src.core.ai_coach import AICoach
                self.state.ai_coach = AICoach(self.config)
                
                # Test the connection
                if self.state.ai_coach.validate_api_connection():
                    self.state.ai_available = True
                    self.gui.update_ai_status(True)
                    self.gui.update_status("✓ AI connected successfully!", "success")
                    self.gui.show_info("AI features are now available!\n\nYou can now use the 'Analyze & Coach' feature.")
                    logger.info("AI coach connected successfully with GUI API key")
                else:
                    raise Exception("API connection test failed")
                    
            except Exception as e:
                self.state.ai_available = False
                self.gui.update_ai_status(False)
                error_msg = str(e)
                if "authentication" in error_msg.lower() or "api" in error_msg.lower():
                    self.gui.update_status("❌ Invalid API key", "error")
                    self.gui.show_error("Invalid API key. Please check your OpenAI API key and try again.")
                else:
                    self.gui.update_status("❌ Connection failed", "error")
                    self.gui.show_error(f"Failed to connect to OpenAI: {error_msg}")
                logger.error(f"AI connection failed: {e}")
                
        except Exception as e:
            logger.error(f"Connect AI error: {e}")
            self.gui.update_status(f"Connection error: {str(e)}", "error")
    
    def cleanup(self) -> None:
        """Clean up resources."""
        if self.state:
            self.state.cleanup()