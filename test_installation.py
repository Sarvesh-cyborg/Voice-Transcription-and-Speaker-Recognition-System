#!/usr/bin/env python3
"""
Test script to verify AI Voice Transcription System installation
"""
import sys
import importlib
from pathlib import Path

def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name}")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name}: {e}")
        return False

def test_file_structure():
    """Test if required files exist"""
    required_files = [
        "backend/main.py",
        "backend/config.py", 
        "backend/audio_processor.py",
        "backend/transcript_merger.py",
        "frontend/app.py",
        "requirements.txt",
        "README.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    else:
        print("✅ All required files present")
        return True

def test_dependencies():
    """Test if all dependencies can be imported"""
    dependencies = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("streamlit", "Streamlit"),
        ("google.generativeai", "Google Generative AI"),
        ("pyannote.audio", "Pyannote Audio"),
        ("torch", "PyTorch"),
        ("librosa", "Librosa"),
        ("soundfile", "SoundFile"),
        ("pydub", "PyDub"),
        ("pandas", "Pandas"),
        ("numpy", "NumPy"),
        ("requests", "Requests")
    ]
    
    print("🔍 Testing dependencies...")
    all_good = True
    
    for module, name in dependencies:
        if not test_import(module, name):
            all_good = False
    
    return all_good

def test_environment():
    """Test environment configuration"""
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠️  .env file not found (copy from env.example)")
        return False
    
    # Check if GEMINI_API_KEY is set
    with open(env_file) as f:
        content = f.read()
        if "GEMINI_API_KEY=your_gemini_api_key_here" in content:
            print("⚠️  Please set your GEMINI_API_KEY in .env file")
            return False
    
    print("✅ Environment configuration looks good")
    return True

def main():
    """Main test function"""
    print("🧪 Testing AI Voice Transcription System Installation")
    print("=" * 60)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Dependencies", test_dependencies),
        ("Environment", test_environment)
    ]
    
    all_passed = True
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        if not test_func():
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("🎉 All tests passed! Your installation is ready.")
        print("\n🚀 You can now start the system:")
        print("   python start_backend.py")
        print("   python start_frontend.py")
    else:
        print("❌ Some tests failed. Please check the issues above.")
        print("\n💡 Try running: python setup.py")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
