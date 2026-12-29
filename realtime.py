import runpy
import sys
from pathlib import Path


if __name__ == "__main__":
    vision = Path(__file__).resolve().parent / "Vision"
    sys.path.insert(0, str(vision))
    runpy.run_path(str(vision / "realtime.py"), run_name="__main__")
