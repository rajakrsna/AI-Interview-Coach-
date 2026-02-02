#!/usr/bin/env python3
"""
Interview Coach AI - GUI Demo

Demo script to show the interface without requiring OpenAI API key.
Author: Krishna M.R
"""

import tkinter as tk
from tkinter import messagebox
from src.config import get_app_config
from src.ui.interface import InterviewCoachGUI


def demo_event_handler(event_type: str, values: dict) -> None:
    """Demo event handler that shows what would happen."""
    if event_type == 'record':
        messagebox.showinfo("Demo", "In the full version, this would start/stop audio recording.")
    elif event_type == 'analyze':
        messagebox.showinfo("Demo", "In the full version, this would analyze the recording and provide AI coaching.")
    else:
        messagebox.showinfo("Demo", f"Event: {event_type} with values: {values}")


def main():
    """Run the GUI demo."""
    try:
        # Get configuration
        config = get_app_config()
        
        # Create GUI with demo event handler
        gui = InterviewCoachGUI(config, demo_event_handler)
        
        # Create and show window
        root = gui.create_main_window()
        
        # Show demo info
        messagebox.showinfo(
            "Demo Mode", 
            "This is a demo of the Interview Coach AI interface.\n\n"
            "To use the full functionality:\n"
            "1. Install dependencies: pip install -r requirements.txt\n"
            "2. Set up your OpenAI API key in .env file\n"
            "3. Run: python main.py\n\n"
            "Click buttons to see demo messages!"
        )
        
        # Run GUI
        gui.run()
        
    except Exception as e:
        print(f"Demo error: {e}")
        messagebox.showerror("Demo Error", f"Error: {str(e)}")


if __name__ == "__main__":
    main()