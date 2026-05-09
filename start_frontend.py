#!/usr/bin/env python3
"""
Frontend startup script for AI Voice Transcription System
"""
import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import streamlit
        import requests
        import pandas
        import numpy
        print("✅ Frontend dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_backend_connection():
    """Check if backend is running"""
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ Backend API is running")
            return True
        else:
            print("❌ Backend API returned error")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend API")
        print("Please start the backend server first: python start_backend.py")
        return False
    except Exception as e:
        print(f"❌ Error checking backend: {e}")
        return False

def start_frontend():
    """Start the Streamlit frontend"""
    print("🎨 Starting AI Voice Transcription Frontend...")
    
    # Change to frontend directory
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False
    
    os.chdir(frontend_dir)
    
    # Start Streamlit
    try:
        print("🌐 Frontend starting on http://localhost:8501")
        print("🛑 Press Ctrl+C to stop the server")
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n🛑 Frontend server stopped")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return False
    
    return True

def main():
    """Main startup function"""
    print("🎤 AI Voice Transcription System - Frontend")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return False
    
    # Check backend connection
    if not check_backend_connection():
        return False
    
    # Start frontend
    return start_frontend()

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
