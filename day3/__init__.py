"""Two-terminal Research Data Analyst demonstration."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "build" / "day3"
TOKEN_FILE = ROOT / "private" / "day3.token"
HOST = "127.0.0.1"
PORT = 8766
URL = f"http://{HOST}:{PORT}/mcp"
