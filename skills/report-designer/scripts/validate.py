#!/usr/bin/env python3
"""Validerar en mall mot kodkatalogen och placeringsreglerna.

    python3 validate.py <spec.json | mall.xlsx>

Tar en mallspec (JSON) eller en färdig Excel-fil i importformatet, t.ex. en
som har redigerats för hand i Excel. Avslutar med kod 1 om det finns fel.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rdlib  # noqa: E402


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = Path(sys.argv[1])

    try:
        if path.suffix.lower() == ".xlsx":
            model = rdlib.read_xlsx(path)
        else:
            model = rdlib.normalize(json.loads(path.read_text(encoding="utf-8")))
    except (ValueError, KeyError) as error:
        sys.exit(f"Kunde inte läsa {path}: {error}")

    report = rdlib.validate(model)
    for tab in model.get("unlisted_tabs", []):
        report.warn(tab, "", f"fliken finns i arbetsboken men inte i {rdlib.META_SHEET} och importeras inte")
    print(report.render())
    sys.exit(1 if report.errors else 0)


if __name__ == "__main__":
    main()
