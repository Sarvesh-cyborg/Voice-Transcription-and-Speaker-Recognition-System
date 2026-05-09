#!/usr/bin/env python3
"""
Backend startup script for AI Voice Transcription System
"""
import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import streamlit
        import google.generativeai
        import pyannote.audio
        import torch
        import librosa
        import soundfile
        import pydub
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists and has required variables"""
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  .env file not found")
        print("Please copy env.example to .env and add your GEMINI_API_KEY")
        return False
    
    # Check for GEMINI_API_KEY
    with open(env_file) as f:
        content = f.read()
        if "GEMINI_API_KEY=your_gemini_api_key_here" in content or "GEMINI_API_KEY=" not in content:
            print("⚠️  Please set your GEMINI_API_KEY in the .env file")
            return False
    
    print("✅ Environment configuration looks good")
    return True

def start_backend():
    """Start the FastAPI backend server"""
    print("🚀 Starting AI Voice Transcription Backend...")
    
    # Change to backend directory
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("❌ Backend directory not found")
        return False
    
    os.chdir(backend_dir)
    
    # Start the server
    try:
        print("🌐 Backend server starting on http://localhost:8000")
        print("📚 API documentation available at http://localhost:8000/docs")
        print("🛑 Press Ctrl+C to stop the server")
        subprocess.run([sys.executable, "main.py"])
    except KeyboardInterrupt:
        print("\n🛑 Backend server stopped")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False
    
    return True

def main():
    """Main startup function"""
    print("🎤 AI Voice Transcription System - Backend")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        return False
    
    # Check environment
    if not check_env_file():
        return False
    
    # Start backend
    return start_backend()

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
