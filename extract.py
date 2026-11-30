import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ["id", "company", "role", "url", "location", "pay", "added", "snapshot_date"]


def extract(notebook):
    """Convert the saved Markdown snapshot to structured records."""
    rows = []
    for cell in notebook["cells"]:
        if cell["cell_type"] != "markdown":
            continue
        lines = "".join(cell["source"]).splitlines()
        for index, line in enumerate(lines):
            if not line.startswith("| Company | Role | Location | Pay | Added"):
                continue
            for line in lines[index + 2:]:
                if not line.startswith("|"):
                    break
                # Split on table separators, keeping escaped pipes inside cells.
                company, role_link, location, pay, added = [
                    part.strip() for part in re.split(r"(?<!\\)\|", line.strip().strip("|"))
                ]
                match = re.fullmatch(r"\[(.*)\]\((https?://.+)\)", role_link)
                if match is None:
                    raise ValueError(f"Unrecognized role link: {role_link}")
                role, url = match.groups()
                company = company.removeprefix("**").removesuffix("**")
                identifier = hashlib.sha256(url.encode()).hexdigest()[:16]
                rows.append(dict(zip(FIELDS, [
                    identifier, company, role, url, location, pay.replace(r"\$", "$"),
                    added, "2026-11-10",
                ])))
    if len(rows) != 130:
        raise ValueError(f"Expected 130 snapshot rows, found {len(rows)}")
    return rows


if __name__ == "__main__":
    notebook = json.loads((ROOT / "Data_in_Hand_COMP_150.ipynb").read_text(encoding="utf-8"))
    rows = extract(notebook)
    with (ROOT / "internships.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Exported {len(rows)} listings to internships.csv.")
