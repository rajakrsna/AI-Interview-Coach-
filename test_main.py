#!/usr/bin/env python3
"""
Test the main application startup
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.getcwd())

def test_main_startup():
    """Test if main.py can start without errors."""
    try:
        print("Testing main application startup...")
        
        # Import main components
        from src.config import get_app_config, validate_configuration
        from src.ui.interface import InterviewCoachGUI
        from src.core.event_handler import EventHandler
        from src.utils.logger import setup_logging
        
        print("✓ All imports successful")
        
        # Test configuration
        setup_logging()
        config = get_app_config()
        print("✓ Configuration loaded")
        
        # Test GUI creation
        gui = InterviewCoachGUI(config, lambda event, values: print(f"Event: {event}, Values: {values}"))
        print("✓ GUI instance created")
        
        # Test event handler
        event_handler = EventHandler(config, gui)
        print("✓ Event handler created")
        
        # Set callback
        gui.event_callback = event_handler.handle_event
        print("✓ Event callback set")
        
        # Test window creation (but don't show it)
        root = gui.create_main_window()
        print("✓ Window created successfully")
        
        # Test button functionality
        print("Testing button event...")
        gui.event_callback("record", {"model": "gpt-4o-mini", "job_role": "Test Role"})
        print("✓ Button event test successful")
        
        # Clean up
        root.destroy()
        event_handler.cleanup()
        
        print("\n🎉 All tests passed! The application should work correctly.")
        print("To run the full application: python main.py")
        
        return True
        
    except Exception as e:
        print(f"✗ Error during startup test: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_main_startup()
    sys.exit(0 if success else 1)