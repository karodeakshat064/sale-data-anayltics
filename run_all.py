import subprocess
import os
import sys

def main():
    print("=========================================")
    print("         RUNNING SALES ASSIGNMENT        ")
    print("=========================================")
    
    # 1. Run build_dataset.py to ensure Excel and CSV are freshly built
    print("\n[Step 1/2] Building Sales Dataset (Excel & CSV)...")
    try:
        result = subprocess.run([sys.executable, "build_dataset.py"], capture_output=True, text=True, check=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error building dataset: {e}")
        print(e.stderr)
        sys.exit(1)
        
    # 2. Launch run_dashboard.py to start local server & open dashboard
    print("\n[Step 2/2] Launching Interactive Visual Dashboard...")
    try:
        # Start run_dashboard.py in the background as a subprocess
        # Using subprocess.Popen so it keeps running without blocking this script
        process = subprocess.Popen([sys.executable, "run_dashboard.py"])
        print("Dashboard server started successfully!")
        print("Opening dashboard in your web browser...")
    except Exception as e:
        print(f"Error launching dashboard: {e}")
        sys.exit(1)
        
    print("\n=========================================")
    print("Execution complete. Server is now running.")
    print("=========================================")

if __name__ == "__main__":
    main()
