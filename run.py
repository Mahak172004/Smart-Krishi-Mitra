"""
Smart Krishi Mitra - Unified Launcher
Starts both FastAPI backend server and Streamlit frontend application.
"""
import subprocess
import sys
import time
import os

def check_dependencies():
    required = ["fastapi", "uvicorn", "streamlit", "requests", "PIL", "pydantic", "gtts"]
    missing = []
    for pkg in required:
        try:
            if pkg == "PIL":
                import PIL
            else:
                __import__(pkg)
        except ImportError:
            missing.append(pkg)
    return missing

def main():
    print("=" * 65)
    print("🌾 SMART KRISHI MITRA - AI FARMING ADVISORY PLATFORM")
    print("=" * 65)
    print("Supervised by: Prof. Seema Patidar")
    print("Team: Mahak Patidar, Mahak Jain, Kushagra Sharma\n")

    missing = check_dependencies()
    if missing:
        print(f"⚠️ Missing dependencies detected: {', '.join(missing)}")
        print("Installing required packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    print("[1/2] Starting FastAPI Backend on http://127.0.0.1:8000 ...")
    backend_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", "8000"],
        cwd=project_dir
    )

    # Wait 2 seconds for backend to start
    time.sleep(2)

    print("[2/2] Starting Streamlit Frontend Web App on http://localhost:8501 ...")
    frontend_proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "frontend/app.py", "--server.port", "8501", "--server.headless", "true"],
        cwd=project_dir
    )

    print("\n✅ Smart Krishi Mitra is up and running successfully!")
    print("👉 Open your browser at: http://localhost:8501")
    print("👉 API Documentation (Swagger Docs): http://127.0.0.1:8000/docs")
    print("\nPress Ctrl+C to terminate both servers.")

    try:
        frontend_proc.wait()
    except KeyboardInterrupt:
        print("\nStopping Smart Krishi Mitra services...")
        frontend_proc.terminate()
        backend_proc.terminate()
        print("Done. Goodbye!")

if __name__ == "__main__":
    main()
