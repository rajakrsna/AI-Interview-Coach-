#!/usr/bin/env python3
"""
Interview Coach AI - Easy Run Script

Simple script to run the application with proper setup.
"""

import sys
import os
import subprocess
from pathlib import Path

def check_virtual_env():
    """Check if virtual environment exists."""
    venv_path = Path("interview_coach_env")
    return venv_path.exists()

def create_virtual_env():
    """Create virtual environment."""
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "interview_coach_env"])
    print("✓ Virtual environment created")

def install_dependencies():
    """Install dependencies in virtual environment."""
    print("Installing dependencies...")
    if os.name == 'nt':  # Windows
        pip_path = "interview_coach_env\\Scripts\\pip"
        python_path = "interview_coach_env\\Scripts\\python"
    else:  # macOS/Linux
        pip_path = "interview_coach_env/bin/pip"
        python_path = "interview_coach_env/bin/python"
    
    subprocess.run([pip_path, "install", "--upgrade", "pip"])
    subprocess.run([pip_path, "install", "-r", "requirements.txt"])
    print("✓ Dependencies installed")
    return python_path

def check_env_file():
    """Check if .env file exists."""
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠ No .env file found")
        print("📝 Creating .env file from template...")
        
        env_example = Path(".env.example")
        if env_example.exists():
            import shutil
            shutil.copy(".env.example", ".env")
            print("✓ .env file created from .env.example")
            print("📋 Please edit .env file and add your OpenAI API key")
        else:
            # Create basic .env file
            with open(".env", "w") as f:
                f.write("# Interview Coach AI - Environment Configuration\n")
                f.write("# Add your OpenAI API key below:\n")
                f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
            print("✓ Basic .env file created")
            print("📋 Please edit .env file and add your OpenAI API key")
        
        return False
    return True

def main():
    """Main setup and run function."""
    print("🎤 Interview Coach AI - Setup & Run")
    print("=" * 40)
    
    # Check and create virtual environment
    if not check_virtual_env():
        create_virtual_env()
    
    # Install dependencies
    python_path = install_dependencies()
    
    # Check .env file
    has_env = check_env_file()
    
    print("\n🚀 Starting Interview Coach AI...")
    
    if not has_env:
        print("⚠ Note: AI features will not work without OpenAI API key")
        print("  Recording will work, but analysis requires API key")
    
    print("📝 Instructions:")
    print("  • Click 'Start Recording' to record audio")
    print("  • Press 'R' key for recording shortcut")
    print("  • Press 'A' key to analyze (requires API key)")
    print("  • Recording works without API key!")
    
    # Run the application
    try:
        subprocess.run([python_path, "main.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")
        print("💡 Try running: python main.py")

if __name__ == "__main__":
    main()