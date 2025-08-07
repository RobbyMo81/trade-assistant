# ===================================================
# Main Application Runner
# File: run_engine.py
# ===================================================

import subprocess
import sys
import os

# Define the sequence of modules to run
# This is our main pipeline
MODULE_SEQUENCE = [
    "data_fetcher.py",
    "signal_calculator.py",
    "strategy_engine.py",
]

def run_module(module_name):
    """Executes a given Python module as a separate process."""
    if not os.path.exists(module_name):
        print(f"Error: Module '{module_name}' not found. Halting execution.")
        sys.exit(1)
        
    print(f"\n--- Running Module: {module_name} ---")
    try:
        # We use subprocess to run each module in its own clean space.
        # This is more robust than importing and calling functions directly.
        process = subprocess.run(
            [sys.executable, module_name], 
            check=True, 
            capture_output=True, 
            text=True
        )
        print(process.stdout)
        if process.stderr:
            print(f"--- Module {module_name} Warnings/Errors ---")
            print(process.stderr)
        print(f"--- Finished Module: {module_name} ---")
        return True
    except subprocess.CalledProcessError as e:
        print(f"!!! FATAL ERROR executing {module_name} !!!")
        print(f"Return Code: {e.returncode}")
        print("--- STDOUT ---")
        print(e.stdout)
        print("--- STDERR ---")
        print(e.stderr)
        return False
    except FileNotFoundError:
        print(f"Error: '{sys.executable}' not found. Is Python installed and in your PATH?")
        return False

if __name__ == "__main__":
    print("==============================================")
    print("Initializing Trading Engine Full Sequence...")
    print("==============================================")
    
    for module in MODULE_SEQUENCE:
        success = run_module(module)
        if not success:
            print(f"\nExecution halted due to an error in {module}.")
            break
            
    print("\n==============================================")
    print("Trading Engine Sequence Complete.")
    print("==============================================")