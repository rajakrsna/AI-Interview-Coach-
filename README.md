# Interview Coach AI

## Overview

Interview Coach AI is a **completely free** and **open-source** interview preparation tool powered by Generative AI. This application helps job seekers practice and improve their interview skills by transcribing practice questions and providing intelligent response suggestions in real-time, building confidence for actual interviews.

## ⚠️ Ethical Use Only ⚠️

> This application is designed **exclusively** for interview preparation and practice. It should **never** be used during actual interviews as this would be unethical and potentially fraudulent. The tool is intended to help you learn, practice, and improve your interview skills in a controlled environment.

## Features

- **🎤 Unlimited Audio Processing**: Record and transcribe unlimited practice interview questions
- **🤖 AI-Powered Speech Recognition**: Uses OpenAI's Whisper model for accurate transcription
- **💡 Intelligent Response Coaching**: Leverages OpenAI's GPT models for generating example answers and feedback
- **🌐 Cross-Platform Compatibility**: Works on Windows, macOS, and Linux
- **🎨 Modern User Interface**: Clean, intuitive tkinter-based interface for effective practice sessions
- **📝 Multiple Response Formats**: Quick tips and detailed example responses
- **🎯 Customizable Practice Sessions**: Tailor practice to specific job roles and industries
- **🆓 Completely Free**: No limitations, no payments, no subscriptions - forever free!

## Requirements

- **Python 3.10+**: Ensure Python is installed on your system (tkinter is included)
- **OpenAI API Key**: Required for AI-powered features (you only pay OpenAI for usage)
- **Audio Input Device**: Microphone or system audio capture (BlackHole on macOS)

## Installation & Setup

### Quick Start (Recommended)

```bash
# Clone or download the project
git clone https://github.com/rajakrsna/AI-Interview-Coach-.git
cd AI-Interview-Coach-

# Run the setup script (creates virtual environment and installs dependencies)
python run.py
```

### Manual Setup

1. **Clone the Repository**:

   ```sh
   git clone https://github.com/rajakrsna/AI-Interview-Coach-.git
   cd AI-Interview-Coach-
   ```

2. **Create Virtual Environment**:

   ```sh
   python -m venv interview_coach_env
   source interview_coach_env/bin/activate  # On Windows: interview_coach_env\Scripts\activate
   ```

3. **Install Dependencies**:

   ```sh
   pip install -r requirements.txt
   ```

4. **Environment Setup**:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to the `.env` file
   - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)

5. **Audio Setup** (Optional):
   - **macOS**: Install [BlackHole](https://github.com/ExistentialAudio/BlackHole) for system audio capture
   - **Other platforms**: Use default microphone input

## Usage

### Running the Application

```bash
# Quick run (recommended)
python run.py

# Or manually with virtual environment
source interview_coach_env/bin/activate  # On Windows: interview_coach_env\Scripts\activate
python main.py

# Or run demo without API key
python working_demo.py
```

### Using the Interface

- **Launch Application**: The GUI will open automatically
- **Enter API Key**: Enter your OpenAI API key directly in the GUI (no file editing needed!)
- **Connect AI**: Click "Connect AI" to test your API key and enable AI features
- **Configure Practice Session**: Select AI model and specify the job role you're practicing for
- **Record Practice Questions**: Press `R` or click the record button to capture practice questions (works without API key!)
- **Get AI Coaching**: Press `A` or click 'Analyze' to receive transcription and response suggestions (requires connected API key)
- **Review Feedback**: Study the AI-generated example responses and coaching tips
- **Practice Unlimited**: No restrictions - practice as much as you want!

### API Key Setup (Easy!)

1. **Get your API key** from [OpenAI Platform](https://platform.openai.com/api-keys)
2. **Enter it in the GUI** - no file editing required!
3. **Click "Connect AI"** to test the connection
4. **Start using AI features** immediately

### Important Notes

- **Recording works without API key** - You can record and save audio files immediately
- **AI analysis requires OpenAI API key** - Transcription and coaching need the API key
- **GUI-based setup** - No need to edit .env files, just enter the key in the interface
- **Secure input** - API key is hidden by default (click 👁 to show/hide)
- **Cost**: Only pay for OpenAI API usage (typically a few cents per session)

## Why It's Free

This tool is completely free because we believe everyone should have access to quality interview preparation resources. The only cost is your OpenAI API usage (typically very affordable - a few cents per session).

## Contact & Support

For questions, suggestions, or support, please contact:
**Email**: rajakrishgo@outlook.com

## Support

Thank you for using this project! If you find it helpful and would like to support my work, kindly consider buying me a coffee. Your support is greatly appreciated!

[![Buy Me A Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/saffronstudios)

**Support Link**: https://buymeacoffee.com/saffronstudios

## Contributions

Contributions are welcome! Please submit pull requests or create issues for improvements.

## License

This project is licensed under the MIT License - completely free for personal and commercial use.

## Acknowledgments

- Inspired by interview preparation best practices
- Powered by [OpenAI](https://openai.com/) technology
- Built for ethical interview skill development
- Made with ❤️ for the community
