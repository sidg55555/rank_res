import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Paths
UPLOAD_DIR = os.path.join(BASE_DIR, "data", "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# Safe directory creation
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)
    print(f"Created upload directory: {UPLOAD_DIR}")
else:
    print(f"Upload directory already exists: {UPLOAD_DIR}")

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
    print(f"Created output directory: {OUTPUT_DIR}")
else:
    print(f"Output directory already exists: {OUTPUT_DIR}")
