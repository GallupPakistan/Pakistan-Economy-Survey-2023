# Entry point for Streamlit Community Cloud.
# Runs the dashboard in eco_census.py from this same folder (no Hugging Face download).
import os
import runpy

runpy.run_path(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "eco_census.py"),
    run_name="__main__",
)
