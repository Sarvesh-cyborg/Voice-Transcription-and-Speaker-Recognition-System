#!/usr/bin/env python3
"""
Setup script for AI Voice Transcription System
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("🎤 AI Voice Transcription System - Setup")
    print("=" * 50)
    print("Setting up your hackathon project...")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def create_virtual_environment():
    """Create virtual environment"""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    try:
        print("🔧 Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def get_pip_command():
    """Get the correct pip command for the virtual environment"""
    if os.name == 'nt':  # Windows
        return Path("venv/Scripts/pip.exe")
    else:  # Unix/Linux/macOS
        return Path("venv/bin/pip")

def get_python_command():
    """Get the correct python command for the virtual environment"""
    if os.name == 'nt':  # Windows
        return Path("venv/Scripts/python.exe")
    else:  # Unix/Linux/macOS
        return Path("venv/bin/python")

def install_dependencies():
    """Install required dependencies"""
    pip_cmd = get_pip_command()
    
    if not pip_cmd.exists():
        print("❌ Virtual environment not found")
        return False
    
    try:
        print("📦 Installing dependencies...")
        print("This may take a few minutes...")
        
        # Upgrade pip first
        subprocess.run([str(pip_cmd), "install", "--upgrade", "pip"], check=True)
        
        # Install requirements
        subprocess.run([str(pip_cmd), "install", "-r", "requirements.txt"], check=True)
        
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def setup_environment():
    """Set up environment file"""
    env_file = Path(".env")
    env_example = Path("env.example")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if not env_example.exists():
        print("❌ env.example file not found")
        return False
    
    try:
        shutil.copy(env_example, env_file)
        print("✅ .env file created from template")
        print("⚠️  Please edit .env file and add your GEMINI_API_KEY")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def make_scripts_executable():
    """Make startup scripts executable on Unix systems"""
    if os.name != 'nt':  # Not Windows
        scripts = ["start_backend.py", "start_frontend.py", "setup.py"]
        for script in scripts:
            script_path = Path(script)
            if script_path.exists():
                os.chmod(script_path, 0o755)

def print_next_steps():
    """Print next steps for the user"""
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next Steps:")
    print("1. Edit .env file and add your GEMINI_API_KEY")
    print("2. Activate virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("3. Start the backend server:")
    print("   python start_backend.py")
    print("4. In a new terminal, start the frontend:")
    print("   python start_frontend.py")
    print("5. Open http://localhost:8501 in your browser")
    print("\n🔑 Get your Gemini API key at: https://makersuite.google.com/app/apikey")
    print("\n📚 For more information, see README.md")

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Create virtual environment
    if not create_virtual_environment():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Setup environment
    if not setup_environment():
        return False
    
    # Make scripts executable
    make_scripts_executable()
    
    # Print next steps
    print_next_steps()
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n❌ Setup failed. Please check the errors above.")
        sys.exit(1)
    else:
        print("\n✅ Setup completed successfully!")
