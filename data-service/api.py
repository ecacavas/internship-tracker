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

from fastapi.responses import Response
import xml.etree.ElementTree as ET


@app.get("/rss")
def rss_feed():
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = "Internship Tracker"
    ET.SubElement(channel, "link").text = "https://internship-tracker-api-apbe.onrender.com"
    ET.SubElement(channel, "description").text = "Latest internship opportunities"
    ET.SubElement(channel, "language").text = "en-us"

    for internship in load_internships():
        item = ET.SubElement(channel, "item")

        ET.SubElement(item, "title").text = (
            internship["company"] + " - " + internship["role"]
        )
        ET.SubElement(item, "link").text = internship["url"]

        ET.SubElement(item, "description").text = (
            "Location: " + internship["location"]
            + " | Pay: " + internship["pay"]
            + " | Added: " + internship["added"]
        )

        ET.SubElement(
            item, "guid", isPermaLink="false"
        ).text = internship["id"]

    return Response(
        content=ET.tostring(rss, encoding="utf-8", xml_declaration=True),
       	media_type="application/rss+xml; charset=utf-8"
    )
