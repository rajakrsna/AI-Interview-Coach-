"""
Interview Coach AI - Main Interface

Modern, clean interface for interview practice sessions using tkinter.
Author: Krishna M.R
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from typing import Dict, Any, Callable, Optional
from loguru import logger


class InterviewCoachGUI:
    """Main GUI class for Interview Coach AI using tkinter."""
    
    def __init__(self, config: Dict[str, Any], event_callback: Callable):
        self.config = config
        self.event_callback = event_callback
        self.root = None
        self.widgets = {}
        self.ai_status = "Unknown"  # Will be updated by event handler
        
    def create_main_window(self) -> tk.Tk:
        """
        Create the main application window.
        
        Returns:
            tkinter root window
        """
        self.root = tk.Tk()
        self.root.title(f"{self.config['app_name']} v{self.config['app_version']}")
        self.root.geometry(f"{self.config['window_width']}x{self.config['window_height']}")
        self.root.resizable(True, True)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')  # Modern looking theme
        
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Create sections
        self._create_header_section(main_frame, 0)
        self._create_control_section(main_frame, 1)
        self._create_results_section(main_frame, 2)
        self._create_footer_section(main_frame, 3)
        
        # Bind keyboard shortcuts
        self.root.bind('<KeyPress-r>', lambda e: self._handle_key_event('record'))
        self.root.bind('<KeyPress-R>', lambda e: self._handle_key_event('record'))
        self.root.bind('<KeyPress-a>', lambda e: self._handle_key_event('analyze'))
        self.root.bind('<KeyPress-A>', lambda e: self._handle_key_event('analyze'))
        
        # Focus on root to capture key events
        self.root.focus_set()
        
        logger.info("Main window created successfully")
        return self.root
    
    def _create_header_section(self, parent: ttk.Frame, row: int) -> None:
        """Create the header section with title and configuration."""
        header_frame = ttk.LabelFrame(parent, text="Configuration", padding="10")
        header_frame.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        header_frame.columnconfigure(1, weight=1)
        header_frame.columnconfigure(3, weight=1)
        
        # Title
        title_label = ttk.Label(
            header_frame, 
            text=self.config["app_name"],
            font=("Helvetica", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=4, pady=(0, 5))
        
        # Subtitle
        subtitle_label = ttk.Label(
            header_frame,
            text="Ethical Interview Preparation & Coaching Tool",
            font=("Helvetica", 10, "italic")
        )
        subtitle_label.grid(row=1, column=0, columnspan=4, pady=(0, 10))
        
        # AI Model selection
        ttk.Label(header_frame, text="AI Model:").grid(row=2, column=0, sticky=tk.W, padx=(0, 5))
        
        self.widgets['model_var'] = tk.StringVar(value=self.config["default_model"])
        model_combo = ttk.Combobox(
            header_frame,
            textvariable=self.widgets['model_var'],
            values=self.config["available_models"],
            state="readonly",
            width=20
        )
        model_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(0, 20))
        self.widgets['model_combo'] = model_combo
        
        # Job Role input
        ttk.Label(header_frame, text="Job Role:").grid(row=2, column=2, sticky=tk.W, padx=(0, 5))
        
        self.widgets['job_role_var'] = tk.StringVar(value=self.config["default_job_role"])
        job_role_entry = ttk.Entry(
            header_frame,
            textvariable=self.widgets['job_role_var'],
            width=25
        )
        job_role_entry.grid(row=2, column=3, sticky=(tk.W, tk.E))
        self.widgets['job_role_entry'] = job_role_entry
        
        # OpenAI API Key input
        ttk.Label(header_frame, text="OpenAI API Key:").grid(row=3, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        
        self.widgets['api_key_var'] = tk.StringVar()
        api_key_entry = ttk.Entry(
            header_frame,
            textvariable=self.widgets['api_key_var'],
            width=40,
            show="*"  # Hide the API key for security
        )
        api_key_entry.grid(row=3, column=1, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        self.widgets['api_key_entry'] = api_key_entry
        
        # Connect API button
        connect_btn = ttk.Button(
            header_frame,
            text="Connect AI",
            command=lambda: self._handle_button_event('connect_ai'),
            width=12
        )
        connect_btn.grid(row=3, column=3, sticky=tk.W, padx=(5, 0), pady=(10, 0))
        self.widgets['connect_btn'] = connect_btn
        
        # Show/Hide API key button
        show_key_btn = ttk.Button(
            header_frame,
            text="👁",
            command=self._toggle_api_key_visibility,
            width=3
        )
        show_key_btn.grid(row=4, column=1, sticky=tk.W, pady=(2, 0))
        self.widgets['show_key_btn'] = show_key_btn
        
        # API key help text
        help_label = ttk.Label(
            header_frame,
            text="Get your API key from: https://platform.openai.com/api-keys",
            font=("Helvetica", 8),
            foreground="gray"
        )
        help_label.grid(row=4, column=2, columnspan=2, sticky=tk.W, pady=(2, 0))
    
    def _create_control_section(self, parent: ttk.Frame, row: int) -> None:
        """Create the control section with record and analyze buttons."""
        control_frame = ttk.Frame(parent, padding="10")
        control_frame.grid(row=row, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.columnconfigure(0, weight=1)
        control_frame.columnconfigure(1, weight=1)
        control_frame.columnconfigure(2, weight=1)
        
        # Section title
        title_label = ttk.Label(
            control_frame,
            text="Practice Session Controls",
            font=("Helvetica", 12, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))
        
        # Record button
        self.widgets['record_btn'] = ttk.Button(
            control_frame,
            text="🎤 Start Recording",
            command=lambda: self._handle_button_event('record'),
            width=20
        )
        self.widgets['record_btn'].grid(row=1, column=0, padx=10, pady=5)
        
        # Analyze button
        self.widgets['analyze_btn'] = ttk.Button(
            control_frame,
            text="🤖 Analyze & Coach",
            command=lambda: self._handle_button_event('analyze'),
            width=20
        )
        self.widgets['analyze_btn'].grid(row=1, column=2, padx=10, pady=5)
        
        # Keyboard shortcuts info
        shortcuts_label = ttk.Label(
            control_frame,
            text="Press 'R' to record | Press 'A' to analyze",
            font=("Helvetica", 9)
        )
        shortcuts_label.grid(row=2, column=0, columnspan=3, pady=(10, 5))
        
        # Status label
        self.widgets['status_var'] = tk.StringVar(value="Ready to practice")
        self.widgets['status_label'] = ttk.Label(
            control_frame,
            textvariable=self.widgets['status_var'],
            font=("Helvetica", 10, "bold"),
            foreground="green"
        )
        self.widgets['status_label'].grid(row=3, column=0, columnspan=3, pady=5)
        
        # AI Status label
        self.widgets['ai_status_var'] = tk.StringVar(value="AI Status: Checking...")
        self.widgets['ai_status_label'] = ttk.Label(
            control_frame,
            textvariable=self.widgets['ai_status_var'],
            font=("Helvetica", 9),
            foreground="blue"
        )
        self.widgets['ai_status_label'].grid(row=4, column=0, columnspan=3, pady=2)
    
    def _create_results_section(self, parent: ttk.Frame, row: int) -> None:
        """Create the results section for displaying transcription and coaching."""
        results_frame = ttk.LabelFrame(parent, text="Practice Results & Coaching", padding="10")
        results_frame.grid(row=row, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        results_frame.columnconfigure(1, weight=1)
        results_frame.rowconfigure(1, weight=1)
        results_frame.rowconfigure(3, weight=1)
        
        # Top row - Transcription and Quick Coaching
        ttk.Label(results_frame, text="📝 Question Transcription", font=("Helvetica", 11, "bold")).grid(
            row=0, column=0, sticky=tk.W, padx=(0, 10)
        )
        ttk.Label(results_frame, text="💡 Quick Coaching Tip", font=("Helvetica", 11, "bold")).grid(
            row=0, column=1, sticky=tk.W
        )
        
        # Transcription text area
        self.widgets['transcription_text'] = scrolledtext.ScrolledText(
            results_frame,
            height=6,
            width=40,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=("Helvetica", 10)
        )
        self.widgets['transcription_text'].grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
        # Quick coaching text area
        self.widgets['quick_coaching_text'] = scrolledtext.ScrolledText(
            results_frame,
            height=6,
            width=40,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=("Helvetica", 10)
        )
        self.widgets['quick_coaching_text'].grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        
        # Detailed coaching section
        ttk.Label(results_frame, text="📚 Detailed Coaching & Example Response", font=("Helvetica", 11, "bold")).grid(
            row=2, column=0, columnspan=2, sticky=tk.W, pady=(10, 5)
        )
        
        self.widgets['detailed_coaching_text'] = scrolledtext.ScrolledText(
            results_frame,
            height=8,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=("Helvetica", 10)
        )
        self.widgets['detailed_coaching_text'].grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def _create_footer_section(self, parent: ttk.Frame, row: int) -> None:
        """Create the footer section with app info and contact."""
        footer_frame = ttk.Frame(parent, padding="5")
        footer_frame.grid(row=row, column=0, sticky=(tk.W, tk.E))
        footer_frame.columnconfigure(0, weight=1)
        
        # Copyright and contact info
        copyright_label = ttk.Label(
            footer_frame,
            text=f"© 2024 {self.config['app_author']} | Contact: {self.config['app_email']} | Free & Open Source",
            font=("Helvetica", 9)
        )
        copyright_label.grid(row=0, column=0, pady=2)
        
        # Ethical use reminder
        ethical_label = ttk.Label(
            footer_frame,
            text="⚠️ For practice only - Never use during actual interviews | 🆓 Forever Free!",
            font=("Helvetica", 9, "bold"),
            foreground="green"
        )
        ethical_label.grid(row=1, column=0, pady=2)
        
        # Exit button
        exit_btn = ttk.Button(
            footer_frame,
            text="Exit",
            command=self._handle_exit,
            width=10
        )
        exit_btn.grid(row=2, column=0, pady=(10, 0))
    
    def _handle_button_event(self, event_type: str) -> None:
        """Handle button click events."""
        self._handle_event(event_type)
    
    def _handle_key_event(self, event_type: str) -> None:
        """Handle keyboard shortcut events."""
        self._handle_event(event_type)
    
    def _handle_event(self, event_type: str) -> None:
        """Handle all events by calling the callback."""
        try:
            values = {
                'model': self.widgets['model_var'].get(),
                'job_role': self.widgets['job_role_var'].get(),
                'api_key': self.widgets['api_key_var'].get()
            }
            self.event_callback(event_type, values)
        except Exception as e:
            logger.error(f"Error handling event {event_type}: {e}")
            self.show_error(f"Error: {str(e)}")
    
    def _toggle_api_key_visibility(self) -> None:
        """Toggle API key visibility."""
        try:
            current_show = self.widgets['api_key_entry'].cget('show')
            if current_show == '*':
                self.widgets['api_key_entry'].configure(show='')
                self.widgets['show_key_btn'].configure(text='🙈')
            else:
                self.widgets['api_key_entry'].configure(show='*')
                self.widgets['show_key_btn'].configure(text='👁')
        except Exception as e:
            logger.warning(f"Could not toggle API key visibility: {e}")
    
    def _handle_exit(self) -> None:
        """Handle application exit."""
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.quit()
    
    def update_status(self, message: str, status_type: str = "info") -> None:
        """
        Update the status display.
        
        Args:
            message: Status message to display
            status_type: Type of status (info, success, error, warning)
        """
        colors = {
            "info": "blue",
            "success": "green",
            "error": "red",
            "warning": "orange"
        }
        
        color = colors.get(status_type, "blue")
        
        try:
            self.widgets['status_var'].set(message)
            self.widgets['status_label'].configure(foreground=color)
            self.root.update_idletasks()
        except Exception as e:
            logger.warning(f"Could not update status: {e}")
    
    def update_record_button(self, is_recording: bool) -> None:
        """Update record button text based on recording state."""
        try:
            if is_recording:
                self.widgets['record_btn'].configure(text="⏹️ Stop Recording")
            else:
                self.widgets['record_btn'].configure(text="🎤 Start Recording")
        except Exception as e:
            logger.warning(f"Could not update record button: {e}")
    
    def update_ai_status(self, available: bool) -> None:
        """Update AI availability status."""
        try:
            if available:
                self.widgets['ai_status_var'].set("AI Status: ✓ Ready (OpenAI connected)")
                self.widgets['ai_status_label'].configure(foreground="green")
            else:
                self.widgets['ai_status_var'].set("AI Status: ⚠ Not available (Set OpenAI API key)")
                self.widgets['ai_status_label'].configure(foreground="orange")
        except Exception as e:
            logger.warning(f"Could not update AI status: {e}")
    
    def enable_controls(self, enabled: bool = True) -> None:
        """Enable or disable control buttons."""
        try:
            state = tk.NORMAL if enabled else tk.DISABLED
            self.widgets['record_btn'].configure(state=state)
            self.widgets['analyze_btn'].configure(state=state)
        except Exception as e:
            logger.warning(f"Could not update controls: {e}")
    
    def clear_results(self) -> None:
        """Clear all results displays."""
        try:
            for text_widget in ['transcription_text', 'quick_coaching_text', 'detailed_coaching_text']:
                widget = self.widgets[text_widget]
                widget.configure(state=tk.NORMAL)
                widget.delete(1.0, tk.END)
                widget.configure(state=tk.DISABLED)
        except Exception as e:
            logger.warning(f"Could not clear results: {e}")
    
    def update_transcription(self, text: str) -> None:
        """Update transcription display."""
        try:
            widget = self.widgets['transcription_text']
            widget.configure(state=tk.NORMAL)
            widget.delete(1.0, tk.END)
            widget.insert(1.0, text)
            widget.configure(state=tk.DISABLED)
        except Exception as e:
            logger.warning(f"Could not update transcription: {e}")
    
    def update_quick_coaching(self, text: str) -> None:
        """Update quick coaching display."""
        try:
            widget = self.widgets['quick_coaching_text']
            widget.configure(state=tk.NORMAL)
            widget.delete(1.0, tk.END)
            widget.insert(1.0, text)
            widget.configure(state=tk.DISABLED)
        except Exception as e:
            logger.warning(f"Could not update quick coaching: {e}")
    
    def update_detailed_coaching(self, text: str) -> None:
        """Update detailed coaching display."""
        try:
            widget = self.widgets['detailed_coaching_text']
            widget.configure(state=tk.NORMAL)
            widget.delete(1.0, tk.END)
            widget.insert(1.0, text)
            widget.configure(state=tk.DISABLED)
        except Exception as e:
            logger.warning(f"Could not update detailed coaching: {e}")
    
    def show_error(self, message: str) -> None:
        """Show error message dialog."""
        messagebox.showerror("Error", message)
    
    def show_info(self, message: str) -> None:
        """Show info message dialog."""
        messagebox.showinfo("Information", message)
    
    def show_warning(self, message: str) -> None:
        """Show warning message dialog."""
        messagebox.showwarning("Warning", message)
    
    def run(self) -> None:
        """Start the GUI main loop."""
        if self.root:
            self.root.mainloop()
        else:
            raise RuntimeError("Window not created. Call create_main_window() first.")