"""Local-only defensive utilities; no discovery, scanning or execution tools."""
from __future__ import annotations
import hashlib
import json
import os
import random
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

CITIES = {
    "Los Angeles": "America/Los_Angeles", "New York": "America/New_York",
    "London": "Europe/London", "Paris": "Europe/Paris", "Tokyo": "Asia/Tokyo",
    "Sydney": "Australia/Sydney", "Singapore": "Asia/Singapore",
    "São Paulo": "America/Sao_Paulo", "Cape Town": "Africa/Johannesburg",
}
def city_time(city):
    return datetime.now(ZoneInfo(CITIES[city])).strftime("%a %d %b  •  %H:%M:%S %Z")

def data_dir():
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
    return Path(base) / "TETRAVY-Defensive"

def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

class Memory:
    def __init__(self, path=None):
        self.path = Path(path) if path is not None else data_dir() / "notes.json"
    def load(self):
        if not self.path.exists():
            return ""
        value = json.loads(self.path.read_text(encoding="utf-8"))
        if not isinstance(value, dict) or not isinstance(value.get("notes"), str):
            raise ValueError("Invalid notes format")
        return value["notes"]
    def save(self, notes):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps({"notes": notes}, ensure_ascii=False), encoding="utf-8")
        temp.replace(self.path)
    def clear(self):
        self.path.unlink(missing_ok=True)

class Minefield:
    def __init__(self, size=8, mines=10, rng=None):
        if size < 2 or not 0 < mines < size * size:
            raise ValueError("Invalid board size")
        self.size = size
        self.count = mines
        self.rng = rng or random.Random()
        self.mines = None
        self.opened = set()
        self.flags = set()
        self.state = "playing"
    def adjacent(self, cell):
        r,c = cell
        return {(i,j) for i in range(max(0,r-1),min(self.size,r+2))
                for j in range(max(0,c-1),min(self.size,c+2)) if (i,j) != cell}
    def flag(self, cell):
        if self.state == "playing" and cell not in self.opened:
            if cell in self.flags: self.flags.remove(cell)
            else: self.flags.add(cell)
    def number(self, cell):
        return len(self.adjacent(cell) & (self.mines or set()))
    def reveal(self, cell):
        if self.state != "playing" or cell in self.flags or cell in self.opened:
            return
        if self.mines is None:
            pool = [(r,c) for r in range(self.size) for c in range(self.size) if (r,c)!=cell]
            self.mines = set(self.rng.sample(pool, self.count))
        if cell in self.mines:
            self.opened.add(cell); self.state = "lost"; return
        pending = [cell]
        while pending:
            cur = pending.pop()
            if cur in self.opened or cur in self.flags or cur in self.mines: continue
            self.opened.add(cur)
            if self.number(cur) == 0:
                pending.extend(self.adjacent(cur) - self.opened)
        if len(self.opened) == self.size ** 2 - self.count: self.state = "won"
