#!/usr/bin/env python3
"""Packar skillen till dist/report-designer.zip för uppladdning i Claude och ChatGPT.

    python3 tools/package.py

Zip-filen innehåller katalogen report-designer/ med SKILL.md överst. Verktygen
för att bygga om katalogen ur Leasify App följer inte med, de behövs bara av
den som underhåller skillen.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "report-designer"
OUT = ROOT / "dist" / "report-designer.zip"
MAINTENANCE = {"refresh_catalog.sh", "dump_app_data.php", "build_catalog.py"}


def main():
    OUT.parent.mkdir(exist_ok=True)
    files = sorted(
        path for path in SKILL.rglob("*")
        if path.is_file() and path.name not in MAINTENANCE
        and "__pycache__" not in path.parts and path.name != ".DS_Store"
    )
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            # Fast tidsstämpel, så att zip-filen bara ändras när innehållet ändras
            info = zipfile.ZipInfo(str(Path("report-designer") / path.relative_to(SKILL)), (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"{OUT.relative_to(ROOT)}: {len(files)} filer, {OUT.stat().st_size // 1024} kB")


if __name__ == "__main__":
    main()
