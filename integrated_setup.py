#!/usr/bin/env python3
"""
Integrated Setup Script for Multi-Tenant RAG Chatbot
Manages Ollama, Backend, and Frontend coordination from a single Python environment
"""

import asyncio
import subprocess
import sys
import os
import time
import threading
import signal
import webbrowser
from pathlib import Path
from typing import Optional
import requests
import json

class IntegratedRAGManager:
    def __init__(self, project_root: Optional[str] = None):
        self.project_root = Path(project_root or os.getcwd())
        self.frontend_path = self.project_root / "frontend" / "company-chatbot"
        self.backend_process = None
        self.frontend_process = None
        self.ollama_process = None
        self.processes = []
        
    def check_ollama_installed(self) -> bool:
        """Check if Ollama is installed and accessible"""
        try:
            result = subprocess.run(["ollama", "--version"], 
                                  capture_output=True, text=True, timeout=10)
            return result.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def check_ollama_running(self) -> bool:
        """Check if Ollama service is running"""
        try:
            response = requests.get("http://localhost:11434/api/version", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def start_ollama_service(self):
        """Start Ollama service if not running"""
        if self.check_ollama_running():
            print("✓ Ollama service already running")
            return True
            
        if not self.check_ollama_installed():
            print("❌ Ollama not found. Please install from https://ollama.ai")
            return False
            
        print("🚀 Starting Ollama service...")
        try:
            # Start Ollama service
            if os.name == 'nt':  # Windows
                self.ollama_process = subprocess.Popen(
                    ["ollama", "serve"],
                    creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
                )
            else:  # Linux/Mac
                self.ollama_process = subprocess.Popen(["ollama", "serve"])
            
            self.processes.append(self.ollama_process)
            
            # Wait for service to start
            for i in range(30):  # Wait up to 30 seconds
                if self.check_ollama_running():
                    print("✓ Ollama service started successfully")
                    return True
                time.sleep(1)
                
            print("❌ Ollama service failed to start")
            return False
            
        except Exception as e:
            print(f"❌ Error starting Ollama: {e}")
            return False
    
    def check_required_models(self) -> bool:
        """Check if required Ollama models are available"""
        required_models = ["llama3.2:1b", "nomic-embed-text"]
        
        try:
            result = subprocess.run(["ollama", "list"], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode != 0:
                return False
                
            available_models = result.stdout.lower()
            missing_models = []
            
            for model in required_models:
                if model.lower() not in available_models:
                    missing_models.append(model)
            
            if missing_models:
                print(f"📥 Downloading required models: {missing_models}")
                for model in missing_models:
                    print(f"  Downloading {model}...")
                    download_result = subprocess.run(
                        ["ollama", "pull", model], 
                        timeout=300  # 5 minutes timeout
                    )
                    if download_result.returncode == 0:
                        print(f"  ✓ {model} downloaded successfully")
                    else:
                        print(f"  ❌ Failed to download {model}")
                        return False
            
            return True
            
        except subprocess.TimeoutExpired:
            print("❌ Timeout checking/downloading models")
            return False
        except Exception as e:
            print(f"❌ Error checking models: {e}")
            return False
    
    def install_frontend_dependencies(self) -> bool:
        """Install frontend dependencies if needed"""
        node_modules = self.frontend_path / "node_modules"
        
        if node_modules.exists():
            print("✓ Frontend dependencies already installed")
            return True
            
        print("📦 Installing frontend dependencies...")
        try:
            result = subprocess.run(
                ["npm", "install"],
                cwd=self.frontend_path,
                timeout=300  # 5 minutes timeout
            )
            
            if result.returncode == 0:
                print("✓ Frontend dependencies installed successfully")
                return True
            else:
                print("❌ Failed to install frontend dependencies")
                return False
                
        except subprocess.TimeoutExpired:
            print("❌ Timeout installing frontend dependencies")
            return False
        except Exception as e:
            print(f"❌ Error installing frontend dependencies: {e}")
            return False
    
    def start_backend_server(self) -> bool:
        """Start the FastAPI backend server"""
        print("🚀 Starting backend server...")
        try:
            venv_python = self.project_root / ".venv" / "Scripts" / "python.exe"
            if not venv_python.exists():
                venv_python = sys.executable  # Fallback to current Python
            
            self.backend_process = subprocess.Popen([
                str(venv_python), "-m", "uvicorn", 
                "app.main:app", 
                "--host", "0.0.0.0", 
                "--port", "8000", 
                "--reload"
            ], cwd=self.project_root)
            
            self.processes.append(self.backend_process)
            
            # Wait for backend to start
            for i in range(30):
                try:
                    response = requests.get("http://localhost:8000/health", timeout=2)
                    if response.status_code == 200:
                        print("✓ Backend server started successfully")
                        return True
                except:
                    pass
                time.sleep(1)
            
            print("⚠️ Backend server started but health check failed")
            return True  # Continue anyway
            
        except Exception as e:
            print(f"❌ Error starting backend server: {e}")
            return False
    
    def start_frontend_server(self) -> bool:
        """Start the React frontend server"""
        print("🚀 Starting frontend server...")
        try:
            env = os.environ.copy()
            env["BROWSER"] = "none"  # Prevent auto-opening browser multiple times
            
            self.frontend_process = subprocess.Popen(
                ["npm", "start"],
                cwd=self.frontend_path,
                env=env
            )
            
            self.processes.append(self.frontend_process)
            
            # Wait for frontend to start
            for i in range(60):  # Frontend takes longer to start
                try:
                    response = requests.get("http://localhost:3000", timeout=2)
                    if response.status_code == 200:
                        print("✓ Frontend server started successfully")
                        return True
                except:
                    pass
                time.sleep(1)
            
            print("⚠️ Frontend server started but may still be loading")
            return True
            
        except Exception as e:
            print(f"❌ Error starting frontend server: {e}")
            return False
    
    def setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        def signal_handler(signum, frame):
            print("\n🛑 Shutting down all services...")
            self.shutdown()
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        if hasattr(signal, 'SIGTERM'):
            signal.signal(signal.SIGTERM, signal_handler)
    
    def shutdown(self):
        """Shutdown all running processes"""
        for process in self.processes:
            if process and process.poll() is None:
                try:
                    if os.name == 'nt':  # Windows
                        process.terminate()
                    else:
                        process.terminate()
                    process.wait(timeout=5)
                except:
                    if os.name == 'nt':
                        process.kill()
                    else:
                        process.kill()
        
        self.processes.clear()
        print("✓ All services stopped")
    
    async def run_integrated_system(self):
        """Run the complete integrated system"""
        print("🤖 Multi-Tenant RAG Chatbot - Integrated Launcher")
        print("=" * 50)
        
        # Setup signal handlers
        self.setup_signal_handlers()
        
        # Step 1: Start Ollama service
        if not self.start_ollama_service():
            return False
        
        # Step 2: Check/download required models
        if not self.check_required_models():
            return False
        
        # Step 3: Install frontend dependencies
        if not self.install_frontend_dependencies():
            return False
        
        # Step 4: Start backend server
        if not self.start_backend_server():
            return False
        
        # Step 5: Start frontend server
        if not self.start_frontend_server():
            return False
        
        # Step 6: Open browser
        print("\n🎉 All services started successfully!")
        print("\n📱 Access URLs:")
        print("   Frontend:    http://localhost:3000")
        print("   Backend API: http://localhost:8000")
        print("   API Docs:    http://localhost:8000/docs")
        print("\n🏢 Demo Companies:")
        print("   • Example Corporation")
        print("   • TechCorp Solutions")
        print("   • Green Valley Healthcare")
        print("   • Elite Legal Partners")
        
        # Open browser after a short delay
        threading.Timer(3.0, lambda: webbrowser.open("http://localhost:3000")).start()
        
        print("\n⌨️  Press Ctrl+C to stop all services")
        
        # Keep running until interrupted
        try:
            while True:
                # Check if any process has died
                for process in self.processes[:]:  # Copy list to avoid modification during iteration
                    if process.poll() is not None:
                        print(f"⚠️ Process {process.pid} has stopped")
                        self.processes.remove(process)
                
                await asyncio.sleep(1)
                
        except KeyboardInterrupt:
            print("\n🛑 Received shutdown signal")
        finally:
            self.shutdown()
        
        return True

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Integrated RAG System Launcher")
    parser.add_argument("--project-root", help="Project root directory")
    args = parser.parse_args()
    
    manager = IntegratedRAGManager(args.project_root)
    
    try:
        asyncio.run(manager.run_integrated_system())
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
