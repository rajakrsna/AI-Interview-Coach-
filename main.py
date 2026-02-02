#!/usr/bin/env python3
"""
Interview Coach AI - Main Application Entry Point

An ethical interview preparation tool powered by AI.
Author: Krishna M.R
"""

import sys
import tkinter as tk
from tkinter import messagebox
from typing import Dict, Any
from loguru import logger

from src.config import get_app_config, validate_configuration
from src.ui.interface import InterviewCoachGUI
from src.core.event_handler import EventHandler
from src.utils.logger import setup_logging


def initialize_application() -> Dict[str, Any]:
    """
    Initialize the application with configuration and logging.
    
    Returns:
        Dict containing application configuration
    """
    setup_logging()
    config = get_app_config()
    
    logger.info("Interview Coach AI starting up...")
    logger.debug(f"Configuration loaded: {config}")
    
    # Validate configuration
    try:
        validate_configuration()
        logger.info("Configuration validation passed")
    except ValueError as e:
        logger.warning(f"Configuration validation: {e}")
    
    return config


def main() -> int:
    """
    Main application entry point.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        # Initialize application
        config = initialize_application()
        
        # Create GUI instance
        gui = InterviewCoachGUI(config, None)  # We'll set the callback after creating event handler
        
        # Create event handler
        event_handler = EventHandler(config, gui)
        
        # Set the event callback in GUI
        gui.event_callback = event_handler.handle_event
        
        # Create and show main window
        root = gui.create_main_window()
        
        logger.info("Application ready - starting GUI")
        
        # Handle window close event
        def on_closing():
            logger.info("Application shutdown requested")
            event_handler.cleanup()
            root.quit()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        # Start GUI main loop
        gui.run()
        
        return 0
        
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        
        # Show error dialog if possible
        try:
            root = tk.Tk()
            root.withdraw()  # Hide the root window
            messagebox.showerror("Fatal Error", f"Fatal error: {str(e)}")
            root.destroy()
        except:
            pass
            
        return 1


if __name__ == "__main__":
    sys.exit(main())