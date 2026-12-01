from fastapi import FastAPI
from pathlib import Path
import csv

app = FastAPI(title="Internship Tracker API")

ROOT = Path(__file__).resolve().parent

CSV_FILE = ROOT / "updated_internships.csv"
BACKUP_FILE = ROOT.parent / "internships.csv"


def load_internships():
    path = CSV_FILE if CSV_FILE.exists() else BACKUP_FILE

    with path.open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


@app.get("/")
def home():
    return {"message": "Internship Tracker API is running"}


@app.get("/internships")
def internships():
    return load_internships()


@app.get("/internships/search")
def search(q: str):
    return [
        item for item in load_internships()
        if q.lower() in " ".join(item.values()).lower()
    ]


@app.get("/stats")
def stats():
    return {"total_internships": len(load_internships())}
