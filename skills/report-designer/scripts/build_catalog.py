#!/usr/bin/env python3
"""Bygger kodkatalogen och mallreferenserna ur rådumpen från Leasify App.

    python3 build_catalog.py <dumpkatalog> [<references-katalog>]

Körs av refresh_catalog.sh. Skriver:
    references/catalog.json            maskinläsbar katalog (används av validate.py)
    references/codes/<sektion>.md      koder per sektion med etikett och förklaring
    references/codes/trans.md          översättningskoder [trans.*]
    references/global-templates.md     översikt över globala mallar och delar
    references/templates/<namn>.md     cellinnehållet i varje del och egen flik

Bara standardbiblioteket.
"""
import datetime
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

CODE = re.compile(r"\[(\$?[!=]\s*)?([a-z][a-z\d_.]+)\]", re.I)

# Sektionens rot (gemener) -> språkfil med etiketter, och dto_helper-sektioner
# med förklaringar. Speglar App\Support\DtoFieldDescription::$sectionMap.
LABEL_FILES = {
    "summary": ["reports_summary"],
    "consolidation": ["reports_consolidation"],
    "k3consolidation": ["reports_local_gaap", "reports_consolidation"],
    "k3": ["reports_local_gaap", "reports_consolidation"],
    "k3booking": ["reports_local_gaap", "reports_consolidation"],
    "booking": ["reports_consolidation"],
    "contracts": ["reports_contracts"],
    "contracts_ended": ["reports_contracts_ended", "reports_contracts"],
    "report": ["reports_intro"],
    "currency": ["reports_intro.currency"],
    "conversion": ["reports_conversion"],
    "rkrr5": ["reports_rkrr5"],
    "translation_reserve": ["reports_translation_reserve"],
}
FALLBACK_LABEL_FILES = [
    "report_dto", "reports_intro", "reports_summary", "reports_consolidation", "reports_conversion",
    "reports_contracts", "reports_contracts_ended", "reports_rkrr5", "reports_translation_reserve",
]
DESCRIPTION_SECTIONS = {
    "contracts": ["contracts"],
    "contracts_ended": ["contracts"],
    "summary": ["summary"],
    "consolidation": ["consolidation"],
    "conversion": ["conversion"],
    "rkrr5": ["rkrr5"],
    "booking": ["booking", "consolidation"],
    "k3consolidation": ["local_gaap"],
    "k3booking": ["local_gaap"],
    "k3": ["local_gaap"],
    "report": ["intro"],
}
SECTION_TITLES = {
    "report": "Intro – rapportens huvud",
    "currency": "Valutakurser",
    "summary": "Sammanfattning – noter och summor",
    "consolidation": "Konsolidering (IFRS 16)",
    "booking": "Bokföringsorder (IFRS 16)",
    "k3consolidation": "Local GAAP / K3 – konsolidering",
    "k3booking": "Local GAAP / K3 – bokföringsorder",
    "k3": "Local GAAP / K3 – debet och kredit",
    "conversion": "Omräkningsdifferens",
    "rkrr5": "RKR R5",
    "translation_reserve": "Omräkningsreserv",
    "contracts": "Avtal (en rad per avtal)",
    "contracts_ended": "Avslutade avtal (en rad per avtal)",
}
# Det som [trans.<nyckel>.*] läses ur, se ReportDesignerParser::loadLangFiles
TRANS_FILES = {
    "intro": "reports_intro",
    "summary": "reports_summary",
    "consolidation": "reports_consolidation",
    "conversion": "reports_conversion",
    "contracts": "reports_contracts",
    "contracts_ended": "reports_contracts_ended",
    "local_gaap": "reports_local_gaap",
    "rkrr5": "reports_rkrr5",
    "translation_reserve": "reports_translation_reserve",
}


def dig(tree, path):
    for part in path.split("."):
        if not isinstance(tree, dict) or part not in tree:
            return None
        tree = tree[part]
    return tree


def flatten(tree, prefix=""):
    """Alla löv som (sökväg, värde)."""
    out = []
    for key, value in tree.items():
        path = f"{prefix}{key}"
        if isinstance(value, dict) and value:
            out += flatten(value, path + ".")
        else:
            out.append((path, value))
    return out


def label(lang, root, path):
    """Etikett för ett fält: sektionens egen språkfil först, sedan alla."""
    # Bara sektionens egna språkfiler: en generell sökning ger fel etikett när
    # samma nyckel finns i en annan sektion (report.name fick avtalens "Kontraktsnamn")
    files = LABEL_FILES.get(root, []) + ["report_dto"]
    segments = path.split(".")
    tails = [".".join(segments[i:]) for i in range(len(segments))]
    for tail in tails:
        for name in files:
            found = dig(lang, name + "." + tail)
            if isinstance(found, str) and found:
                return found
    return ""


def description(lang, root, field):
    for section in DESCRIPTION_SECTIONS.get(root, []) + ["structure"]:
        found = dig(lang, f"dto_helper.{section}.{field}")
        if isinstance(found, str) and found:
            return found
    return ""


def col_name(index):
    name = ""
    index += 1
    while index > 0:
        index -= 1
        name = chr(65 + index % 26) + name
        index //= 26
    return name


def slug(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def cell_text(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


# --------------------------------------------------------------------------
# Katalogen
# --------------------------------------------------------------------------

def build_sections(skeleton, contract_fields, sv, en):
    sections = {}

    for key, tree in skeleton.items():
        root = key.lower()
        if root in ("generator", "contracts", "contracts_ended"):
            continue

        fields = {}
        prefixes = []
        lists = []
        wildcards = []
        for path, value in flatten(tree):
            if isinstance(value, dict):  # tomt objekt = kundspecifika nycklar
                wildcards.append(path.lower())
                continue
            path = path.lower()
            head, _, field = path.rpartition(".")
            if head not in prefixes:
                prefixes.append(head)
            if isinstance(value, list):
                lists.append(path)
            fields.setdefault(field, {
                "sv": label(sv, root, path),
                "en": label(en, root, path),
                "desc": description(sv, root, field),
            })

        paths = [p.lower() for p, v in flatten(tree) if not isinstance(v, dict)]
        sections[root] = {
            "root": root,
            "kind": "scalar",
            "title": SECTION_TITLES.get(root, root),
            "prefixes": prefixes,
            "paths": paths,
            "lists": lists,
            "wildcards": wildcards,
            "fields": fields,
        }

    for root in ("contracts", "contracts_ended"):
        fields = {}
        for field in contract_fields:
            fields[field] = {
                "sv": label(sv, root, field),
                "en": label(en, root, field),
                "desc": description(sv, root, field),
            }
        sections[root] = {
            "root": root,
            "kind": "array",
            "title": SECTION_TITLES[root],
            "prefixes": [""],
            "paths": list(fields),
            "lists": [],
            "wildcards": [],
            "fields": fields,
        }

    return sections


def build_trans(sv, en):
    def collect(lang):
        out = {}
        for key, name in TRANS_FILES.items():
            for path, value in flatten(lang.get(name, {})):
                if isinstance(value, str):
                    out[f"{key}.{path}".lower()] = value
        for path, value in flatten(dig(lang, "reports_intro.currency") or {}):
            if isinstance(value, str):
                out[f"currency.{path}".lower()] = value
        return out

    def collect_forecast(lang):
        return {path.lower(): value for path, value in flatten(lang.get("forecast", {})) if isinstance(value, str)}

    standard_sv, standard_en = collect(sv), collect(en)
    forecast_sv, forecast_en = collect_forecast(sv), collect_forecast(en)
    return (
        {k: {"sv": v, "en": standard_en.get(k, "")} for k, v in standard_sv.items()},
        {k: {"sv": v, "en": forecast_en.get(k, "")} for k, v in forecast_sv.items()},
    )


def used_codes(designers):
    """Koder som de globala mallarna faktiskt använder, per rapporttyp."""
    usage = {}
    for designer in designers:
        for sheet in designer["worksheets"]:
            for row in sheet["data"]:
                for value in row or []:
                    if not isinstance(value, str):
                        continue
                    for marker, code in CODE.findall(value):
                        usage.setdefault(code.lower(), set()).add(designer["report_type"])
    return usage


def dead_codes(catalog, usage):
    """Koder i de globala mallarna som inte går att slå upp, block- och generatorprefix borträknat."""
    known = set(catalog["forecast_codes"])
    for section in catalog["sections"].values():
        known |= {f"{section['root']}.{p}" for p in section["paths"]}
    dead = set()
    for code, types in usage.items():
        root, _, rest = code.partition(".")
        if root == "block":
            if rest in ("code", "name") or re.fullmatch(r"keys\.\d+", rest):
                continue
            code, (root, _, rest) = rest, rest.partition(".")
        elif root == "generator":
            code = ".".join(rest.split(".")[1:])
            root, _, rest = code.partition(".")
        if root == "trans":
            if rest not in catalog["trans"] and not (rest in catalog["trans_forecast"] and "FORECAST" in types):
                dead.add(code)
        elif code not in known and code not in catalog["sections"] and not code.startswith("report.meta."):
            dead.add(code)
    return sorted(dead)


def forecast_section(designers):
    """Forecast har en egen dto som inte finns i skelettet. Koderna tas ur den globala forecastmallen."""
    codes = []
    for designer in designers:
        if designer["report_type"] != "FORECAST":
            continue
        for sheet in designer["worksheets"]:
            for row in sheet["data"]:
                for value in row or []:
                    if not isinstance(value, str):
                        continue
                    for marker, code in CODE.findall(value):
                        code = code.lower()
                        if code.split(".")[0] in ("periods", "combinations", "contracts", "contractsended") and code not in codes:
                            codes.append(code)
    return codes


# --------------------------------------------------------------------------
# Markdown
# --------------------------------------------------------------------------

def write_section_md(target, section, usage):
    root = section["root"]
    lines = [f"# `{root}` – {section['title']}", ""]

    if section["kind"] == "array":
        lines += [
            f"Arraykod: skriv `[{root}.<fält>]` ensam i en cell. Den expanderas nedåt med en rad per avtal.",
            "Inget index och ingen nivå. Lägg rubrikraden ovanför och ingenting under.",
            "",
        ]
    else:
        prefixes = [p for p in section["prefixes"] if p]
        if prefixes and "" in section["prefixes"]:
            lines += [f"Kodform: `[{root}.<fält>]`, eller `[{root}.<prefix>.<fält>]` för fälten som ligger under:", ""]
            lines += [", ".join(f"`{p}`" for p in prefixes), ""]
        elif prefixes:
            lines += ["Kodform: `[" + root + ".<prefix>.<fält>]` där prefix är något av:", ""]
            lines += [", ".join(f"`{p}`" for p in prefixes), ""]
        else:
            lines += [f"Kodform: `[{root}.<fält>]`.", ""]
        if section["wildcards"]:
            lines += [
                "Kundspecifika nycklar (finns bara i en riktig rapport): "
                + ", ".join(f"`[{root}.{w}.<nyckel>]`" for w in section["wildcards"]) + ".",
                "",
            ]
        if section["lists"]:
            lines += ["Listor (inte skalära värden, ger tom cell som vanlig kod): " + ", ".join(f"`{p}`" for p in section["lists"]) + ".", ""]

    # Fält som inte finns under alla prefix
    partial = {}
    if section["kind"] != "array" and len(section["prefixes"]) > 1:
        for field in section["fields"]:
            have = [p for p in section["prefixes"] if (f"{p}.{field}" if p else field) in section["paths"]]
            if len(have) != len(section["prefixes"]) and have != [""]:
                partial[field] = [p or "roten" for p in have]

    lines += ["| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |", "|---|---|---|---|---|"]
    for field, info in section["fields"].items():
        used = any(code.startswith(root + ".") and code.endswith("." + field) for code in usage)
        note = info["desc"]
        if field in partial:
            note = (note + " " if note else "") + "Finns bara under: " + ", ".join(partial[field]) + "."
        lines.append(f"| `{field}` | {cell_text(info['sv'])} | {cell_text(info['en'])} | {'ja' if used else ''} | {cell_text(note)} |")

    (target / f"{root}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_trans_md(target, trans, trans_forecast):
    lines = [
        "# `trans` – översättningskoder",
        "",
        "`[trans.<nyckel>]` byts mot texten på rapportens språk. Använd dem för rubriker och radetiketter",
        "så att mallen fungerar på alla språk. Fast text går också bra, men översätts inte.",
        "",
        "## Standardmallar (alla typer utom FORECAST)",
        "",
        "| Kod | Svenska | Engelska |",
        "|---|---|---|",
    ]
    for key, text in trans.items():
        lines.append(f"| `[trans.{key}]` | {cell_text(text['sv'])} | {cell_text(text['en'])} |")
    lines += [
        "",
        "## Forecastmallar",
        "",
        "I en mall av typen FORECAST ligger dessutom språkfilen `forecast` direkt under `trans`.",
        "",
        "| Kod | Svenska | Engelska |",
        "|---|---|---|",
    ]
    for key, text in trans_forecast.items():
        lines.append(f"| `[trans.{key}]` | {cell_text(text['sv'])} | {cell_text(text['en'])} |")
    (target / "trans.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def block_range(sheet):
    if sheet.get("blockStartX1") is not None and sheet.get("blockStartY1") is not None \
            and sheet.get("blockStartX2") is not None and sheet.get("blockStartY2") is not None:
        return f"{col_name(sheet['blockStartX1'])}{sheet['blockStartY1'] + 1}:{col_name(sheet['blockStartX2'])}{sheet['blockStartY2'] + 1}"
    if sheet.get("blockStart") is not None and sheet.get("blockEnd") is not None:
        return f"rad {sheet['blockStart'] + 1}–{sheet['blockEnd'] + 1} (äldre radbaserat block)"
    return None


def sheet_md(sheet):
    lines = []
    meta = [f"fliknamn `{sheet['worksheetName']}`"]
    block = block_range(sheet)
    if block:
        meta.append(f"block `{block}`")
    permission = {k: v for k, v in (sheet.get("permission") or {}).items() if v}
    if permission:
        meta.append("visas bara vid: " + ", ".join(permission))
    lines += ["- " + ", ".join(meta), ""]

    styles = sheet.get("style") if isinstance(sheet.get("style"), dict) else {}
    cells = sheet.get("cells") if isinstance(sheet.get("cells"), dict) else {}

    lines += ["| Cell | Innehåll | Format | Stil |", "|---|---|---|---|"]
    for y, row in enumerate(sheet["data"]):
        formulas = 0
        skipped = []
        for x, value in enumerate(row or []):
            if value is None or str(value).strip() == "":
                continue
            name = f"{col_name(x)}{y + 1}"
            # Långa rader med samma formel per kolumn (forecast): visa de två första
            if isinstance(value, str) and value.startswith("="):
                formulas += 1
                if formulas > 2:
                    skipped.append(name)
                    continue
            meta_cell = cells.get(name) if isinstance(cells.get(name), dict) else {}
            fmt = meta_cell.get("customFormat") or meta_cell.get("format") or ""
            style = styles.get(name) if isinstance(styles.get(name), str) else ""
            style = ";".join(p.strip() for p in style.split(";") if p.strip() and p.strip() not in ("font-size:12px", "text-align:left"))
            lines.append(f"| {name} | `{cell_text(value)}` | {('`' + fmt + '`') if fmt else ''} | {style} |")
        if skipped:
            lines.append(f"| {skipped[0]}–{skipped[-1]} | *samma formel, förskjuten en kolumn i taget* |  |  |")
    return lines


def write_templates(target, designers):
    templates_dir = target / "templates"
    for old in templates_dir.glob("*.md"):
        old.unlink()

    parts = {d["id"]: d for d in designers if d["report_type"] == "PART"}
    part_files = {}

    for part in parts.values():
        name = "del-" + slug(part["name"])
        part_files[part["id"]] = name
        lines = [f"# Del: {part['name']}", "", f"Delad flik (`report_type = PART`), id {part['id']} i den lokala databasen.", ""]
        for sheet in part["worksheets"]:
            lines += sheet_md(sheet)
        (templates_dir / f"{name}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    overview = [
        "# Globala mallar och delar",
        "",
        "Genererad ur den lokala databasen av `scripts/refresh_catalog.sh`. Visar de aktiva globala mallarna",
        "och Leasifys delade flikar (delar). Använd dem som förebild för uppställning, koder och stil.",
        "",
        "En flik som är kopplad till en del hämtar sitt innehåll från delen när mallen öppnas och när",
        "rapporten genereras. Cellinnehållet står då i delens fil.",
        "",
        "## Delar",
        "",
        "| Del | Fliknamn | Rader | Block | Fil |",
        "|---|---|---|---|---|",
    ]
    for part in parts.values():
        sheet = part["worksheets"][0]
        overview.append(
            f"| {part['name']} | `{sheet['worksheetName']}` | {len(sheet['data'])} | {block_range(sheet) or ''} | [templates/{part_files[part['id']]}.md](templates/{part_files[part['id']]}.md) |"
        )

    overview += ["", "## Mallar", ""]
    own_seen = {}
    for designer in designers:
        if designer["report_type"] == "PART":
            continue
        flags = ["global"] if designer["is_global"] else []
        if designer["is_default"]:
            flags.append("standard för typen")
        overview += [f"### {designer['name']} (`{designer['report_type']}`)", "", ", ".join(flags) + f", id {designer['id']}", "", "| # | Fliknamn | Källa | Villkor |", "|---|---|---|---|"]
        own_lines = []
        for index, sheet in enumerate(designer["worksheets"]):
            ref = sheet.get("partRef") or {}
            part = parts.get(int(ref.get("designerId") or 0))
            permission = ", ".join(k for k, v in (sheet.get("permission") or {}).items() if v)
            if part:
                source = f"del [{part['name']}](templates/{part_files[part['id']]}.md)"
            else:
                digest = hashlib.sha1(json.dumps(sheet["data"], sort_keys=True).encode()).hexdigest()
                if digest in own_seen:
                    source = f"egen flik, samma innehåll som i [{own_seen[digest][0]}](templates/{own_seen[digest][1]}.md)"
                else:
                    file_name = "mall-" + slug(designer["name"])
                    own_seen[digest] = (designer["name"], file_name)
                    source = f"egen flik, se [templates/{file_name}.md](templates/{file_name}.md)"
                    own_lines += [f"## Flik {index + 1}: {sheet['worksheetName']}", ""] + sheet_md(sheet) + [""]
            overview.append(f"| {index + 1} | `{sheet['worksheetName']}` | {source} | {permission} |")
        overview.append("")
        if own_lines:
            file_name = "mall-" + slug(designer["name"])
            header = [f"# Mall: {designer['name']} (`{designer['report_type']}`)", "", "Bara de flikar som inte hämtas från en del.", ""]
            (templates_dir / f"{file_name}.md").write_text("\n".join(header + own_lines) + "\n", encoding="utf-8")

    (target / "global-templates.md").write_text("\n".join(overview) + "\n", encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    raw = Path(sys.argv[1])
    target = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "references"
    (target / "codes").mkdir(parents=True, exist_ok=True)
    (target / "templates").mkdir(parents=True, exist_ok=True)

    load = lambda name: json.loads((raw / name).read_text(encoding="utf-8"))
    skeleton, contract_fields = load("skeleton.json"), load("contract_fields.json")
    sv, en, designers = load("lang-sv.json"), load("lang-en.json"), load("designers.json")

    sections = build_sections(skeleton, contract_fields, sv, en)
    # report.meta är kundens egna specialkoder: tom i skelettet, fri nyckel i en riktig rapport
    report = sections["report"]
    report["paths"] = [p for p in report["paths"] if p != "meta"]
    report["fields"].pop("meta", None)
    report["lists"] = [p for p in report["lists"] if p != "meta"]
    report["wildcards"] = ["meta"]
    trans, trans_forecast = build_trans(sv, en)
    usage = used_codes(designers)

    catalog = {
        "generated": datetime.date.today().isoformat(),
        "report_types": load("report_types.json"),
        "sections": sections,
        "forecast_codes": forecast_section(designers),
        "trans": trans,
        "trans_forecast": trans_forecast,
        "parts": [
            {"name": d["name"], "worksheetName": d["worksheets"][0]["worksheetName"]}
            for d in designers if d["report_type"] == "PART" and d["worksheets"]
        ],
        "used_in_global_templates": sorted(usage),
    }
    (target / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    for old in (target / "codes").glob("*.md"):
        old.unlink()
    for section in sections.values():
        write_section_md(target / "codes", section, usage)
    write_trans_md(target / "codes", trans, trans_forecast)
    write_templates(target, designers)

    unknown = dead_codes(catalog, usage)
    catalog["dead_codes"] = unknown
    (target / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if unknown:
        with (target / "global-templates.md").open("a", encoding="utf-8") as handle:
            handle.write("\n".join([
                "## Koder i mallarna som saknas i appens data",
                "",
                "De här koderna står i en global mall men finns varken i rapportens data eller i språkfilerna.",
                "De ger inget värde. Kopiera dem inte till nya mallar.",
                "",
                *[f"- `[{code}]`" for code in unknown],
                "",
            ]))
    print(f"{len(sections)} sektioner, {sum(len(s['fields']) for s in sections.values())} fält, {len(trans)} + {len(trans_forecast)} trans-koder")
    if unknown:
        print("Koder i globala mallar som saknas i katalogen (kontrollera):")
        for code in unknown:
            print("  ", code)


if __name__ == "__main__":
    main()
