#!/usr/bin/env python3
"""Bygger en Excel-fil i Leasifys importformat ur en mallspec (JSON).

    python3 build_xlsx.py <spec.json> [<ut.xlsx>] [--force]

Specen valideras först mot kodkatalogen. Vid fel skrivs ingen fil, om inte
--force anges. Formatet beskrivs i references/excel-format.md.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rdlib  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    if not args:
        sys.exit(__doc__)

    spec_path = Path(args[0])
    out_path = Path(args[1]) if len(args) > 1 else spec_path.with_suffix(".xlsx")

    try:
        model = rdlib.normalize(json.loads(spec_path.read_text(encoding="utf-8")))
    except (ValueError, KeyError) as error:
        sys.exit(f"Kunde inte läsa specen: {error}")

    report = rdlib.validate(model)
    print(report.render())
    if report.errors and not force:
        sys.exit("Ingen fil skrevs. Rätta felen, eller kör med --force.")

    try:
        rdlib.write_xlsx(model, out_path)
    except ValueError as error:
        sys.exit(f"Kunde inte skriva filen: {error}")
    for sheet in model["sheets"]:
        details = [f"{len(sheet['cells'])} celler"]
        if sheet["part"]:
            details = [f"del {sheet['part']}"]
        if sheet["block"]:
            details.append(f"block {sheet['block']}")
        if sheet["permission"]:
            details.append("visas vid " + ", ".join(sheet["permission"]))
        print(f"  {sheet['tab']} ({sheet['name']}): {', '.join(details)}")
    note = f", {len(report.warnings)} varningar att ta ställning till" if report.warnings else ""
    print(f"Skrev {out_path} ({len(model['sheets'])} flikar + {rdlib.META_SHEET}){note}")


if __name__ == "__main__":
    main()
