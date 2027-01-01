"""Update only the latest-paper block using packaged registration metadata."""
import datetime
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START, END = "<!-- GST-LATEST-START -->", "<!-- GST-LATEST-END -->"
PATTERN = re.compile(r"v2\.[0-9]+")


def read_metadata(path, version):
    text = path.read_text(encoding="utf-8-sig")
    heading = re.search(r"(?im)^#{1,6}\s+Title\s*$", text)
    if heading:
        title = next((line.strip() for line in text[heading.end():].splitlines() if line.strip()), "")
    else:
        title = ""
    # Supports both the historical Registration bullet fields and fixed fields.
    def field(name):
        values = re.findall(rf"(?im)^(?:[ \t]*[-*][ \t]+)?{re.escape(name)}:[ \t]*(.+?)\s*$", text)
        if len(set(values)) != 1:
            raise ValueError(f"Missing or ambiguous {name} in {path}")
        return values[0].strip()
    v, date, doi = field("Version"), field("Publication date"), field("DOI")
    if v != version or not re.fullmatch(r"10\.5281/zenodo\.[0-9]+", doi):
        raise ValueError(f"Invalid DOI/version in {path}")
    if not title or title.startswith("#") or "<" in title or ">" in title:
        raise ValueError(f"Invalid title in {path}")
    if datetime.date.fromisoformat(date).isoformat() != date:
        raise ValueError(f"Non-ISO date in {path}")
    return title, date, doi


def main():
    candidates = [p for p in ROOT.iterdir() if p.is_dir() and not p.is_symlink()
                  and PATTERN.fullmatch(p.name)]
    if not candidates:
        print("No version directories registered; README unchanged.")
        return
    latest = max(candidates, key=lambda p: int(p.name[3:]))
    title, date, doi = read_metadata(latest / "ZENODO.md", latest.name)
    block = f"{START}\n**GST {latest.name}**\n\n{title}\n\nPublication date: {date}\n\nhttps://doi.org/{doi}\n\n[Research materials and reproducibility resources](./{latest.name}/)\n{END}"
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    if old.count(START) != 1 or old.count(END) != 1 or old.index(START) >= old.index(END):
        raise ValueError("README latest-paper markers missing or ambiguous")
    updated = old[:old.index(START)] + block + old[old.index(END) + len(END):]
    if updated != old:
        readme.write_text(updated, encoding="utf-8", newline="\n")
        print(f"README updated to {latest.name}")
    else:
        print("README already current.")


if __name__ == "__main__":
    main()
