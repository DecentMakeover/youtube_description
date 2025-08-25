#!/usr/bin/env python
"""
YouTube Cover Description Generator - Web App Startup Script
"""

import sys
import subprocess
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import flask
        import werkzeug
        print("✅ Flask dependencies found")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        return False

def install_dependencies():
    """Install missing dependencies using uv."""
    print("📦 Installing Flask dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "uv", "pip", "install", "flask", "werkzeug"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def main():
    print("🎵 YouTube Cover Description Generator - Web App")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists("web_app.py"):
        print("❌ Error: web_app.py not found in current directory")
        print("Please run this script from the description directory")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("\nInstalling missing dependencies...")
        if not install_dependencies():
            print("❌ Failed to install dependencies. Please install manually:")
            print("   uv pip install flask werkzeug")
            sys.exit(1)
    
    print("\n🚀 Starting web application...")
    print("📱 The web interface will be available at: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Start the Flask app
        subprocess.run([sys.executable, "web_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Web app stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting web app: {e}")

if __name__ == "__main__":
    main()
