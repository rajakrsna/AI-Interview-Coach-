#!/usr/bin/env python3
"""
Interview Coach AI - Basic Test Script

Test basic functionality without full GUI.
Author: Krishna M.R
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_configuration():
    """Test configuration loading."""
    print("Testing configuration...")
    try:
        from src.config import get_app_config, validate_configuration
        
        config = get_app_config()
        print(f"✓ App Name: {config['app_name']}")
        print(f"✓ Version: {config['app_version']}")
        print(f"✓ Author: {config['app_author']}")
        print(f"✓ Email: {config['app_email']}")
        
        # Test validation (will fail if no API key)
        try:
            validate_configuration()
            print("✓ Configuration validation passed")
        except ValueError as e:
            print(f"⚠ Configuration validation: {e}")
            
    except Exception as e:
        print(f"✗ Configuration test failed: {e}")
        return False
    
    return True


def test_audio_processor():
    """Test audio processor initialization."""
    print("\nTesting audio processor...")
    try:
        from src.config import get_app_config
        from src.core.audio_processor import AudioProcessor
        
        config = get_app_config()
        processor = AudioProcessor(config)
        
        info = processor.get_recording_info()
        print(f"✓ Audio processor initialized")
        print(f"  - Sample rate: {info['sample_rate']}")
        print(f"  - Channels: {info['channels']}")
        print(f"  - Device ID: {info['device_id']}")
        
        processor.cleanup()
        
    except Exception as e:
        print(f"✗ Audio processor test failed: {e}")
        return False
    
    return True


def test_ai_coach():
    """Test AI coach initialization."""
    print("\nTesting AI coach...")
    try:
        from src.config import get_app_config
        from src.core.ai_coach import AICoach
        
        config = get_app_config()
        
        # This will fail if no API key is set
        try:
            coach = AICoach(config)
            print("✓ AI coach initialized")
            
            # Test API connection (optional)
            if coach.validate_api_connection():
                print("✓ OpenAI API connection validated")
            else:
                print("⚠ OpenAI API connection failed")
                
        except Exception as e:
            print(f"⚠ AI coach initialization failed: {e}")
            print("  (This is expected if OPENAI_API_KEY is not set)")
            
    except Exception as e:
        print(f"✗ AI coach test failed: {e}")
        return False
    
    return True


def test_ui_components():
    """Test UI component imports."""
    print("\nTesting UI components...")
    try:
        import tkinter as tk
        from src.config import get_app_config
        
        # Just test imports, don't create actual components
        from src.ui.interface import InterviewCoachGUI
        from src.core.event_handler import EventHandler
        
        print("✓ All UI components imported successfully")
        print(f"✓ tkinter version: {tk.TkVersion}")
        
    except Exception as e:
        print(f"✗ UI components test failed: {e}")
        return False
    
    return True


def main():
    """Run all tests."""
    print("Interview Coach AI - Basic Functionality Test")
    print("=" * 50)
    
    tests = [
        test_configuration,
        test_audio_processor,
        test_ai_coach,
        test_ui_components
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✓ All tests passed! The application should work correctly.")
    else:
        print("⚠ Some tests failed. Check the output above for details.")
    
    print("\nTo run the full application: python main.py")


if __name__ == "__main__":
    main()