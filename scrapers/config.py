import os
from pathlib import Path

WORKING_DIR = Path(__file__).parent.absolute()
WRITE_DIR = WORKING_DIR / "data"
WRITE_DIR.mkdir(exist_ok=True)

START_URL = os.getenv("BASE_URL")
