"""JSON persistence helpers."""
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data.json"


def load_data():
    """Load stored data. Return empty lists if the file does not exist yet."""
    if not DATA_FILE.exists():
        return {"students": [], "courses": []}
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("The JSON root must be an object.")
        students = data.get("students", [])
        courses = data.get("courses", [])
        if not isinstance(students, list) or not isinstance(courses, list):
            raise ValueError("Students and courses must be lists.")
        return {"students": students, "courses": courses}
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Warning: Could not read data.json ({error}). Starting with empty data.")
        return {"students": [], "courses": []}


def save_data(data):
    """Save students and courses to JSON."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Error: Could not save data: {error}")
        return False
    return True
