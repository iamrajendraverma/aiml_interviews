import sys
from pathlib import Path

# src/ is not a package, so make its modules (main, data, model, http_client) importable.
SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))
