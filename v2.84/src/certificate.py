"""Common paths, proof bounds and tab-separated table writer."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THRESHOLD = 610
GAP_BASE = 947
OFFSET = 33

def save(dest, name, header, records):
    dest.mkdir(parents=True, exist_ok=True)
    with (dest/name).open('w', encoding='ascii', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(records)

CORNERS = ((0,560), (1120,-76))
LARGE = 2238
