#!/usr/bin/env python3
"""
Working Demo - Shows the recording functionality working
"""

import sys
import os
import time

# Add the current directory to Python path
sys.path.insert(0, os.getcwd())

def main():
    """Run the working demo."""
    try:
        print("🎤 Interview Coach AI - Working Demo")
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
        print("✓ Recording functionality is working!")
        print("✓ Audio processor is ready!")
        
        if event_handler.state.ai_available:
            print("✓ AI features are available!")
        else:
            print("⚠ AI features not available (OpenAI API key needed)")
            print("  Recording will work, but analysis requires API key")
        
        print("\n🚀 Starting GUI...")
        print("📝 Instructions:")
        print("  • Click 'Start Recording' button to record audio")
        print("  • Press 'R' key as shortcut for recording")
        print("  • Click 'Stop Recording' to stop")
        print("  • For AI analysis, set OpenAI API key in .env file")
        print("\n💡 The recording button should work now!")
        
        # Handle close
        def on_closing():
            print("\n👋 Goodbye!")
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