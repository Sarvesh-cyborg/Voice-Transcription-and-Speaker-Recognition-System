#!/usr/bin/env python3
"""
Startup script for the AI Voice Transcription System
Runs both backend (FastAPI) and frontend (HTML/CSS/JS) servers
"""

import subprocess
import sys
import os
import time
import signal
import threading
from pathlib import Path

class AppManager:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.running = True

        # region agent log
        def _agent_log(hypothesis_id: str, location: str, message: str, data: dict | None = None, run_id: str = "pre-fix") -> None:
            try:
                import json as _json, time as _time, os as _os
                payload = {
                    "id": f"log_{int(_time.time() * 1000)}_{_os.getpid()}",
                    "timestamp": int(_time.time() * 1000),
                    "runId": run_id,
                    "hypothesisId": hypothesis_id,
                    "location": location,
                    "message": message,
                    "data": data or {},
                }
                with open(r"c:\Users\Sarveshvar\Downloads\ai-to-voice-main\ai-to-voice-main\.cursor\debug.log", "a", encoding="utf-8") as f:
                    f.write(_json.dumps(payload, ensure_ascii=False) + "\n")
            except Exception:
                pass
        self._agent_log = _agent_log
        # endregion agent log

    def _popen_env(self) -> dict:
        """
        Ensure subprocess stdout/stderr can print Unicode even when piped.
        On Windows, piped stdout defaults to legacy encodings (cp1252) which can crash on emoji.
        """
        env = dict(os.environ)
        env.setdefault("PYTHONIOENCODING", "utf-8")
        env.setdefault("PYTHONUTF8", "1")
        return env
        
    def start_backend(self):
        """Start the FastAPI backend server"""
        try:
            print("Starting Backend Server...")
            self._agent_log("H1", "start_app.py:start_backend", "Starting backend subprocess", {"host": "127.0.0.1", "port": 8000})
            backend_cmd = [
                sys.executable, "-m", "uvicorn", 
                "backend.main:app", 
                "--host", "127.0.0.1",
                "--port", "8000"
            ]
            
            self.backend_process = subprocess.Popen(
                backend_cmd,
                cwd=os.getcwd(),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1,
                env=self._popen_env(),
            )
            self._agent_log("H1", "start_app.py:start_backend", "Backend subprocess started", {"pid": self.backend_process.pid})
            
            # Monitor backend output
            def monitor_backend():
                for line in iter(self.backend_process.stdout.readline, ''):
                    if self.running:
                        print(f"[BACKEND] {line.strip()}")
                    else:
                        break
            
            threading.Thread(target=monitor_backend, daemon=True).start()
            
            # Wait briefly; do not claim success if the subprocess already exited
            time.sleep(1)
            if self.backend_process.poll() is not None:
                self._agent_log("H1", "start_app.py:start_backend", "Backend subprocess exited early", {"returncode": self.backend_process.returncode})
                return False
            print("Backend server started (process running)")
            
        except Exception as e:
            print(f"Error starting backend: {e}")
            self._agent_log("H1", "start_app.py:start_backend", "Exception starting backend", {"error": str(e)})
            return False
        
        return True
    
    def start_frontend(self):
        """Start the HTML frontend server"""
        try:
            print("Starting Frontend Server...")
            self._agent_log("H2", "start_app.py:start_frontend", "Starting frontend subprocess", {"host": "127.0.0.1", "port": 3000})
            frontend_cmd = [sys.executable, "frontend/server.py"]
            
            self.frontend_process = subprocess.Popen(
                frontend_cmd,
                cwd=os.getcwd(),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1,
                env=self._popen_env(),
            )
            self._agent_log("H2", "start_app.py:start_frontend", "Frontend subprocess started", {"pid": self.frontend_process.pid})
            
            # Monitor frontend output
            def monitor_frontend():
                for line in iter(self.frontend_process.stdout.readline, ''):
                    if self.running:
                        print(f"[FRONTEND] {line.strip()}")
                    else:
                        break
            
            threading.Thread(target=monitor_frontend, daemon=True).start()
            
            time.sleep(1)
            if self.frontend_process.poll() is not None:
                self._agent_log("H2", "start_app.py:start_frontend", "Frontend subprocess exited early", {"returncode": self.frontend_process.returncode})
                return False
            print("Frontend server started (process running)")
            
        except Exception as e:
            print(f"Error starting frontend: {e}")
            self._agent_log("H2", "start_app.py:start_frontend", "Exception starting frontend", {"error": str(e)})
            return False
        
        return True
    
    def stop_servers(self):
        """Stop both servers"""
        print("\nStopping servers...")
        self.running = False
        
        if self.backend_process:
            try:
                self.backend_process.terminate()
                self.backend_process.wait(timeout=5)
                print("Backend server stopped")
            except subprocess.TimeoutExpired:
                self.backend_process.kill()
                print("Backend server force killed")
            except Exception as e:
                print(f"Error stopping backend: {e}")
        
        if self.frontend_process:
            try:
                self.frontend_process.terminate()
                self.frontend_process.wait(timeout=5)
                print("Frontend server stopped")
            except subprocess.TimeoutExpired:
                self.frontend_process.kill()
                print("Frontend server force killed")
            except Exception as e:
                print(f"Error stopping frontend: {e}")
    
    def run(self):
        """Run the application"""
        print("AI Voice Transcription System")
        print("=" * 50)
        
        # Check if we're in the right directory
        if not os.path.exists("backend/main.py"):
            print("Please run this script from the project root directory")
            sys.exit(1)
        
        # Start backend
        if not self.start_backend():
            print("Failed to start backend server")
            sys.exit(1)
        
        # Start frontend
        if not self.start_frontend():
            print("Failed to start frontend server")
            self.stop_servers()
            sys.exit(1)
        
        print("\nApplication is running!")
        print("Frontend: http://127.0.0.1:3000")
        print("Backend API: http://127.0.0.1:8000")
        print("API Docs: http://127.0.0.1:8000/docs")
        print("\nPress Ctrl+C to stop the application")
        print("-" * 50)
        
        try:
            # Keep the main thread alive
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\nShutdown requested by user")
        finally:
            self.stop_servers()
            print("Goodbye!")

def main():
    """Main function"""
    # Set up signal handlers
    def signal_handler(signum, frame):
        print(f"\nReceived signal {signum}")
        sys.exit(0)
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Create and run app manager
    app_manager = AppManager()
    app_manager.run()

if __name__ == "__main__":
    main()
