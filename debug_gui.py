#!/usr/bin/env python3
"""
Debug GUI - Test the interface components
"""

import tkinter as tk
from tkinter import messagebox
from src.config import get_app_config
from src.ui.interface import InterviewCoachGUI


def debug_event_handler(event_type: str, values: dict) -> None:
    """Debug event handler to test button functionality."""
    print(f"Event received: {event_type}")
    print(f"Values: {values}")
    messagebox.showinfo("Debug", f"Button clicked: {event_type}\nValues: {values}")


def main():
    """Run the debug GUI."""
    try:
        # Get configuration
        config = get_app_config()
        
        print("Creating GUI...")
        
        # Create GUI with debug event handler
        gui = InterviewCoachGUI(config, debug_event_handler)
        
        print("Creating window...")
        
        # Create and show window
        root = gui.create_main_window()
        
        print("Window created successfully!")
        print("Testing button functionality...")
        
        # Test the event handler directly
        print("Testing direct event call...")
        gui.event_callback("test", {"model": "test", "job_role": "test"})
        
        # Show debug info
        messagebox.showinfo(
            "Debug Mode", 
            "Debug mode active!\n\n"
            "Click the buttons to test functionality.\n"
            "Check the console for debug output."
        )
        
        # Run GUI
        gui.run()
        
    except Exception as e:
        print(f"Debug error: {e}")
        import traceback
        traceback.print_exc()
        messagebox.showerror("Debug Error", f"Error: {str(e)}")


if __name__ == "__main__":
    main()