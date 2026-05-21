# pylint: disable=line-too-long
import json
from pathlib import Path
from datetime import datetime
from exception import StorageError

DATA_DIR = Path("data")

# Path
# pathlib.Path is the modern way to handle file paths — cross-platform, object-oriented. Replaces old os.path string juggling.
# DATA_DIR
# A Path object, not a plain string. Means you can do DATA_DIR / "file.json" instead of os.path.join("data", "file.json").

def save_result(name: str, data: dict) -> Path:
    try:
        DATA_DIR.mkdir(exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = DATA_DIR / f"{name}_{timestamp}.json"

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        return filename
    except OSError as e:
        raise StorageError(str(DATA_DIR), str(e))

# mkdir
# exist_ok=True means no error if the folder already exists. Without it, running twice would crash.
# / operator
# DATA_DIR / f"{name}_{timestamp}.json" — the / operator on Path objects joins paths. Reads naturally left-to-right.
# with open
# Context manager — automatically closes the file even if an exception occurs. Always prefer this over manual f.close().
# indent=2
# Makes the JSON human-readable on disk. Skip it for compact machine-only files.
# OSError
# Covers disk full, permission denied, invalid path — any OS-level file failure. Wrapping it as StorageError keeps the abstraction clean for callers.

def load_result(filepath: str | Path) -> dict:
    path = Path(filepath)
    try: 
        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise StorageError(str(DATA_DIR), str(e))
    except OSError as e:
        raise StorageError(str(DATA_DIR), str(e))
    
# str | Path
# Union type hint — accepts either a string or a Path. The | syntax is Python 3.10+. Wrapping in Path(filepath) normalises both.
# explicit check
# Raising FileNotFoundError yourself gives a clear message. Without the check you'd still get an error — just a less helpful one from open().
    
# JSONDecodeError
# If a file is corrupted or only half-written, json.load() raises this. Without catching it you'd get a confusing traceback from deep inside the stdlib.

def list_results(name: str) -> list[Path]:
    if not DATA_DIR.exists():
        return []
    files = sorted(DATA_DIR.glob(f"{name}_*.json"))
    return files

# glob()
# Path.glob(pattern) returns matching files as a generator. Wrapping in sorted() gives chronological order since filenames include timestamps.
# list[Path]
# Return type annotation. list[Path] (lowercase) works from Python 3.9+. Before 3.9 you'd need from typing import List and List[Path].


# TEST THE MAIN 
if __name__ == "__main__":
    sample = {"user": "shrey", "stars": 42, "repos": 15}

    saved = save_result("github", sample)
    print(f"Saved to: {saved}")

    loaded = load_result(saved)
    print(f"Loaded data: {loaded}")

    all_files = list_results("github")
    print(f"All files: {all_files}")

# test inline
# Run python storage.py directly to verify everything works before wiring it into main.py. This is a good habit for every module you write.