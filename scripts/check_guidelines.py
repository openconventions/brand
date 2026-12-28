"""The table of minimum sizes in docs/guidelines.md says what src/identity.json says."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    wanted = {}
    for asset in json.loads((ROOT / "src/identity.json").read_text(encoding="utf-8"))["assets"]:
        size = asset["minWidth"]
        row = (f"{size['px']} px", f"{size['mm']} mm", f"{asset['clearSpace']:.0%} of height")
        wanted.setdefault((asset.get("layout") or asset["kind"]).capitalize(), set()).add(row)
    text = (ROOT / "docs/guidelines.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| (\w+) \| (\d+ px) \| (\d+ mm) \| (\d+% of height) \|$", text, re.M)
    found = {name: {tuple(row)} for name, *row in rows}
    if found != wanted:
        print(f"docs/guidelines.md: the table of sizes says {found}, src/identity.json {wanted}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
