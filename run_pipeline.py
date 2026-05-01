import subprocess
import sys

def run_script(script_name, description):
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    result = subprocess.run([sys.executable, script_name], cwd=r"C:\Users\chsh1\OneDrive\Desktop\Project")
    if result.returncode != 0:
        print(f"❌ {script_name} failed with return code {result.returncode}")
    else:
        print(f"✅ {script_name} completed successfully")
    return result.returncode

if __name__ == "__main__":
    print("IPL 2026 Data Pipeline Runner")
    print("This will run all steps in sequence: Extraction → Bronze → Silver → Gold")
    
    steps = [
        ("1.data_extraction.py", "Data Extraction from Wikipedia"),
        ("2.database_connection.py", "Database & Schema Creation"),
        ("3.data_loading_bronze.py", "Load Data to Bronze Layer"),
        ("4.data_cleaning_silver.py", "Clean Data to Silver Layer"),
        ("5.data_transform_gold.py", "Transform Data to Gold Layer"),
    ]
    
    for script, desc in steps:
        code = run_script(script, desc)
        if code != 0:
            print(f"\nPipeline stopped due to error in {script}")
            break
    else:
        print(f"\n{'='*60}")
        print("✅ All pipeline steps completed!")
        print(f"{'='*60}")
        print("\nTo launch the Streamlit dashboard, run:")
        print("streamlit run 6.streamlit_eda.py")
