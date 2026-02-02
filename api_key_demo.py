#!/usr/bin/env python3
"""
API Key Demo - Shows the new GUI API key functionality
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.getcwd())

def main():
    """Run the API key demo."""
    try:
        print("🔑 Interview Coach AI - API Key GUI Demo")
        print("=" * 50)
        
        # Import and initialize
        from src.config import get_app_config
        from src.ui.interface import InterviewCoachGUI
        from src.core.event_handler import EventHandler
        from src.utils.logger import setup_logging
        
        # Setup
        setup_logging()
        config = get_app_config()
        
        # Create GUI and event handler
        gui = InterviewCoachGUI(config, None)
        event_handler = EventHandler(config, gui)
        gui.event_callback = event_handler.handle_event
        
        # Create window
        root = gui.create_main_window()
        
        print("✓ Application initialized successfully!")
        print("✓ New API key input field added to GUI!")
        print("✓ Recording functionality works without API key!")
        
        print("\n🚀 Starting GUI with new features...")
        print("📝 New Features:")
        print("  • OpenAI API Key input field in the GUI")
        print("  • 'Connect AI' button to test the connection")
        print("  • Show/Hide API key button (👁)")
        print("  • Real-time AI status indicator")
        print("  • No need to edit .env files!")
        
        print("\n💡 How to use:")
        print("  1. Enter your OpenAI API key in the GUI")
        print("  2. Click 'Connect AI' to test the connection")
        print("  3. Recording works immediately (no API key needed)")
        print("  4. Analysis works after connecting AI")
        
        print("\n🔗 Get API key from: https://platform.openai.com/api-keys")
        
        # Handle close
        def on_closing():
            print("\n👋 Demo completed!")
            event_handler.cleanup()
            root.quit()
        
        root.protocol("WM_DELETE_WINDOW", on_closing)
        
        # Start GUI
        gui.run()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()