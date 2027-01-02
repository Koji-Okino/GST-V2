"""Common paths, proof bounds and tab-separated table writer."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THRESHOLD = 592
GAP_BASE = 917
OFFSET = 32

def save(dest, name, header, records):
    dest.mkdir(parents=True, exist_ok=True)
    with (dest/name).open('w', encoding='ascii', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(records)

CORNERS = ((0,520), (1040,-74))
LARGE = 2078
