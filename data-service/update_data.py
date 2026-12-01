import csv
import hashlib
import re
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCE = (
    "https://raw.githubusercontent.com/dreamworkhq/"
    "Open-Tech-Internships-2027/main/BUSINESS.md"
)

FIELDS = [
    "id", "company", "role", "url",
    "location", "pay", "added", "snapshot_date"
]

OUTPUT = ROOT / "data-service" / "updated_internships.csv"


def download_internships():
    with urllib.request.urlopen(SOURCE, timeout=60) as response:
        content = response.read().decode("utf-8")

    rows = {}

    for line in content.splitlines():
        if not line.startswith("|"):
            continue

        parts = [
            part.strip()
            for part in re.split(
                r"(?<!\\)\|", line.strip().strip("|")
            )
        ]

        if len(parts) != 5:
            continue

        company, role_link, location, pay, added = parts

        match = re.fullmatch(
            r"\[(.*)\]\((https?://.+)\)", role_link
        )

        if not match:
            continue

        role, url = match.groups()
        identifier = hashlib.sha256(
            url.encode()
        ).hexdigest()[:16]

        rows[identifier] = {
            "id": identifier,
            "company": company.strip("*"),
            "role": role,
            "url": url,
            "location": location,
            "pay": pay.replace(r"\$", "$"),
            "added": added,
            "snapshot_date": date.today().isoformat()
        }

    if not rows:
        raise ValueError("No internships found. Update cancelled.")

    return list(rows.values())


if __name__ == "__main__":
    rows = download_internships()

    temporary = OUTPUT.with_suffix(".tmp")

    with temporary.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    temporary.replace(OUTPUT)

    print(f"Successfully downloaded {len(rows)} internships.")
    print(f"Updated on: {date.today()}")
    print(f"Saved to: {OUTPUT}")

