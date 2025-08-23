#!/usr/bin/env python3
"""
🚀 AI Knowledge Base Bot - Simple Deployment Script
This script will get your AI bot running quickly and reliably.
"""

import os
import sys
import subprocess
import platform

def print_banner():
    """Print deployment banner"""
    print("🚀" * 50)
    print("🚀 AI Knowledge Base Bot - Simple Deployment")
    print("🚀" * 50)
    print()

def check_python():
    """Check Python version"""
    version = sys.version_info
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    
    if version < (3, 8):
        print("❌ Python 3.8+ is required")
        return False
    return True

def install_dependencies():
    """Install required packages"""
    print("📦 Installing dependencies...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def run_app():
    """Run the Streamlit application"""
    print("🚀 Starting AI Knowledge Base Bot...")
    print("🌐 The app will open in your browser at: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the application")
    print()
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error running application: {e}")

def main():
    """Main deployment function"""
    print_banner()
    
    # Check Python
    if not check_python():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies. Please check your internet connection.")
        sys.exit(1)
    
    # Run the application
    run_app()

if __name__ == "__main__":
    main()
