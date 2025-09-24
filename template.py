import os
from pathlib import Path

project_name = "resume_screening_agent"

# List of files and folders to create
list_of_files = [
    # Root files
    "app.py",
    "config.py",
    "requirements.txt",
    "README.md",
    
    # Modules
    f"modules/__init__.py",
    "modules/file_loader.py",
    "modules/embedding.py",
    "modules/ranking.py",
    "modules/utils.py",
    
    # Services
    "services/__init__.py",
    "services/resume_ranker.py",
    "services/jd_parser.py",
    
    # Data folders
    "data/uploads/",        # Gitkeep to ensure folder exists
    "data/sample_resumes/",
    "data/job_descriptions/",
    
    # Outputs folders
    "outputs/",
    
    # Tests
    "tests/__init__.py",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    # Create directories if they don't exist
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        print(f"Creating directory: {filedir} for file: {filename}")

    # Create empty file if it doesn't exist or is empty
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as fp:
            pass
        print(f"Creating empty file: {filepath}")
    else:
        print(f"File already exists: {filepath}, skipping creation.")
