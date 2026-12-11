from pathlib import Path
import sys


def resource_path(relative_path: str) -> str:
    if getattr(sys, "frozen", False):
        base_path = Path(getattr(sys, "_MEIPASS"))
    else:
        base_path = Path.cwd()

    return str(base_path / relative_path)
