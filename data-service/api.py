from fastapi import FastAPI
from pathlib import Path
import csv

app = FastAPI(title="Internship Tracker API")

CSV_FILE = Path(__file__).resolve().parent.parent / "internships.csv"


def load_internships():
    with CSV_FILE.open(encoding="utf-8") as file:
        return list(csv.DictReader(file))


@app.get("/")
def home():
    return {"message": "Internship Tracker API is running"}


@app.get("/internships")
def internships():
    return load_internships()

from fastapi import FastAPI
from pathlib import Path
import csv

app = FastAPI(title="Internship Tracker API")

CSV_FILE = Path(__file__).resolve().parent.parent / "internships.csv"


def load_internships():
    with CSV_FILE.open(encoding="utf-8") as file:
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
