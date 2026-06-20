"""
Master pipeline runner
Runs complete Mutual Fund Analytics workflow
"""

import subprocess

scripts = [
    "data_ingestion.py",
    "Day2.py",
    "EDA_Analysis.py",
    "live_nav_fetch.py",
    "performance_analytics.py",
]

for script in scripts:
    try:
        print(f"\nRunning {script}...")
        subprocess.run(
            ["python", script],
            check=True
        )
        print(f"{script} completed successfully")

    except subprocess.CalledProcessError:
        print(f"Error while executing {script}")
        break

print("\nPipeline execution completed")