"""Delad kod för build_xlsx.py och validate.py.

En mall beskrivs som en "spec" (JSON, se references/excel-format.md). Härifrån
kan den valideras mot kodkatalogen, skrivas som .xlsx och läsas tillbaka ur en
.xlsx. Bara standardbiblioteket, så skripten går att köra var som helst.
"""
import difflib
import json
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "references" / "catalog.json"

META_SHEET = "_leasify"
FORMAT_VERSION = 1
PERMISSIONS = ("ifrs", "currency_convert", "rkrr5")
BLOCK_REPORT_TYPES = ("GENERATOR", "TOTAL", "PART")
WORKSHEET_NAME_MAX = 30  # redigeraren klipper fliknamnet vid 30 tecken
TAB_NAME_MAX = 31  # Excels gräns
TAB_FORBIDDEN = set("[]:*?/\\")

# Samma mönster som App\Modules\Report\ReportDesignerParser
CODE = re.compile(r"\[[a-z][a-z\d_.]+\]", re.I)
HIDE = re.compile(r"\[(\$?!\s*|\$?=\s*)[a-z][a-z\d_.]+\]", re.I)
BRACKETED = re.compile(r"\[[^\[\]]*\]")
CELL_REF = re.compile(r"(?<![A-Z])(\$?)([A-Z]{1,3})(\$?)(\d+)", re.I)
# Vanliga svenska funktionsnamn. Formler skrivs med engelska namn.
SWEDISH_FUNCTIONS = {
    "SUMMA": "SUM", "OM": "IF", "OMFEL": "IFERROR", "MEDEL": "AVERAGE", "ANTAL": "COUNT", "AVRUNDA": "ROUND",
    "OCH": "AND", "ELLER": "OR", "INTE": "NOT", "VÄNSTER": "LEFT", "HÖGER": "RIGHT", "LÄNGD": "LEN",
    "SAMMANFOGA": "CONCATENATE", "LETARAD": "VLOOKUP", "PRODUKTSUMMA": "SUMPRODUCT", "SUMMA.OM": "SUMIF",
}
SUM_RANGE = re.compile(r"\b([A-Z]{1,3})(\d+):([A-Z]{1,3})(\d+)", re.I)


# --------------------------------------------------------------------------
# Celladresser
# --------------------------------------------------------------------------

def col_index(letters):
    index = 0
    for char in letters.upper():
        index = index * 26 + (ord(char) - 64)
    return index - 1


def col_name(index):
    name = ""
    index += 1
    while index > 0:
        index -= 1
        name = chr(65 + index % 26) + name
        index //= 26
    return name


def parse_cell(name):
    match = re.fullmatch(r"\$?([A-Za-z]{1,3})\$?(\d+)", name.strip())
    if not match:
        raise ValueError(f"ogiltig celladress: {name!r}")
    return col_index(match.group(1)), int(match.group(2)) - 1


def cell_name(x, y):
    return f"{col_name(x)}{y + 1}"


def parse_range(text):
    """'A3:J3' eller 'B2' -> (x1, y1, x2, y2), 0-baserat."""
    start, _, end = text.strip().partition(":")
    x1, y1 = parse_cell(start)
    x2, y2 = parse_cell(end or start)
    return min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)


def range_name(x1, y1, x2, y2):
    return f"{cell_name(x1, y1)}:{cell_name(x2, y2)}"


# --------------------------------------------------------------------------
# Spec -> normaliserad modell
# --------------------------------------------------------------------------

def default_tab(name, index):
    """Excel-fliknamn ur designerns fliknamn: '[trans.summary.title]' -> 'summary'."""
    match = re.fullmatch(r"\[trans\.([a-z\d_.]+)\]", name.strip(), re.I)
    if match:
        parts = [p for p in match.group(1).split(".") if p not in ("title", "sheets")]
        base = "_".join(parts) or match.group(1).replace(".", "_")
    else:
        base = "".join("_" if c in TAB_FORBIDDEN else c for c in name).strip() or f"Flik{index + 1}"
    return base[:TAB_NAME_MAX]


def normalize(spec):
    """Gör om en spec till en modell med celler som {(x, y): värde}."""
    model = {
        "name": spec.get("name", ""),
        "description": spec.get("description", ""),
        "report_type": str(spec.get("report_type", "")).upper(),
        "language": spec.get("language", ""),
        "sheets": [],
    }
    used_tabs = set()

    for index, sheet in enumerate(spec.get("sheets", [])):
        cells = {}
        for y, row in enumerate(sheet.get("data", []) or []):
            for x, value in enumerate(row or []):
                if value is not None and str(value) != "":
                    cells[(x, y)] = value
        for name, value in (sheet.get("cells", {}) or {}).items():
            if value is not None and str(value) != "":
                cells[parse_cell(name)] = value

        name = sheet.get("name", "")
        tab = sheet.get("tab") or default_tab(name, index)
        base, counter = tab, 2
        while not sheet.get("tab") and tab.lower() in used_tabs:
            suffix = f"_{counter}"
            tab = base[:TAB_NAME_MAX - len(suffix)] + suffix
            counter += 1
        used_tabs.add(tab.lower())

        permission = sheet.get("permission") or []
        if isinstance(permission, dict):
            permission = [key for key, value in permission.items() if value]

        model["sheets"].append({
            "name": name,
            "tab": tab,
            "cells": cells,
            "block": sheet.get("block") or None,
            "permission": list(permission),
            "part": sheet.get("part") or None,
            "columns": sheet.get("columns", {}) or {},
            "rows": sheet.get("rows", {}) or {},
            "styles": sheet.get("styles", []) or [],
        })

    return model


# --------------------------------------------------------------------------
# Validering
# --------------------------------------------------------------------------

class Catalog:
    def __init__(self, path=CATALOG_PATH):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self.data = data
        self.sections = data["sections"]
        self.report_types = data["report_types"]
        self.trans = data["trans"]
        self.trans_forecast = data["trans_forecast"]
        self.forecast_codes = set(data["forecast_codes"])
        # Koder som de globala mallarna använder men som saknas i appens data
        self.dead = set(data.get("dead_codes", []))
        self.parts = {part["name"].lower(): part for part in data.get("parts", [])}
        self.scalars = set()
        self.nodes = set()
        for root, section in self.sections.items():
            self.nodes.add(root)
            if section["kind"] == "array":
                continue
            for path in section["paths"]:
                self.scalars.add(f"{root}.{path}")
                segments = path.split(".")
                for i in range(1, len(segments)):
                    self.nodes.add(root + "." + ".".join(segments[:i]))

    def suggest(self, code):
        pool = list(self.scalars) + [f"{r}.{f}" for r, s in self.sections.items() if s["kind"] == "array" for f in s["paths"]]
        return difflib.get_close_matches(code, pool, n=3, cutoff=0.75)

    def classify(self, code, report_type):
        """-> (typ, meddelande). typ: scalar | array | matrix | trans | node | list | wild | dead | unknown."""
        code = code.lower()
        root, _, rest = code.partition(".")

        if code in self.dead:
            return "dead", "koden står i en global mall men saknas i rapportens data och ger inget värde. Ta bort den"

        if root == "trans":
            if rest in self.trans or (report_type == "FORECAST" and rest in self.trans_forecast):
                return "trans", ""
            if rest in self.trans_forecast:
                return "trans", "översättningen finns bara i forecastmallar (report_type FORECAST)"
            close = difflib.get_close_matches(rest, list(self.trans) + list(self.trans_forecast), n=3, cutoff=0.75)
            return "unknown", "okänd översättningsnyckel" + (f", menade du: {', '.join('[trans.' + c + ']' for c in close)}" if close else "")

        # Forecast har en egen dto: periods.* och combinations.* är tabeller som
        # breder ut sig åt höger och nedåt, contracts.* är en rad per avtal
        if code in self.forecast_codes and (report_type == "FORECAST" or root not in self.sections):
            kind = "matrix" if root in ("periods", "combinations") else "array"
            return kind, "" if report_type == "FORECAST" else "koden hör till forecastmallar (report_type FORECAST)"

        section = self.sections.get(root)
        if section is None:
            return "unknown", f"okänd sektion '{root}'"

        if section["kind"] == "array":
            if rest in section["fields"]:
                return "array", ""
            if code in self.forecast_codes:
                return "array", "fältet finns bara i forecastmallar (report_type FORECAST)"
            close = self.suggest(code)
            return "unknown", "okänt fält" + (f", menade du: {', '.join('[' + c + ']' for c in close)}" if close else "")

        if code in self.scalars:
            if rest in section.get("lists", []):
                return "list", "koden pekar på en lista och ger en tom cell"
            return "scalar", ""
        if any(rest.startswith(w + ".") for w in section.get("wildcards", [])):
            return "wild", ""
        if code in self.nodes:
            return "node", "koden pekar på en gren, inte ett värde. Lägg till nivå och fält"
        close = self.suggest(code)
        return "unknown", "okänd kod" + (f", menade du: {', '.join('[' + c + ']' for c in close)}" if close else "")


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, sheet, cell, message):
        self.items.append((level, sheet, cell, message))

    def error(self, sheet, cell, message):
        self.add("FEL", sheet, cell, message)

    def warn(self, sheet, cell, message):
        self.add("VARNING", sheet, cell, message)

    @property
    def errors(self):
        return [item for item in self.items if item[0] == "FEL"]

    @property
    def warnings(self):
        return [item for item in self.items if item[0] == "VARNING"]

    def render(self):
        lines = []
        for level, sheet, cell, message in self.items:
            where = " ".join(part for part in (sheet, cell) if part)
            lines.append(f"{level:8} {where + ': ' if where else ''}{message}")
        lines.append(f"{len(self.errors)} fel, {len(self.warnings)} varningar")
        return "\n".join(lines)


def validate(model, catalog=None):
    catalog = catalog or Catalog()
    report = Report()
    report_type = model["report_type"]

    if not model["name"]:
        report.error("", "", "mallen saknar namn (name)")
    if report_type not in catalog.report_types:
        report.error("", "", f"okänd report_type '{report_type}'. Giltiga: {', '.join(catalog.report_types)}")
    if not model["sheets"]:
        report.error("", "", "mallen har inga flikar")
    if model["language"] and not re.fullmatch(r"[a-z]{2}(-[A-Z]{2})?", model["language"]):
        report.error("", "", f"language '{model['language']}' ska vara en språkkod som sv eller en-GB, eller utelämnas")
    if report_type == "PART" and len(model["sheets"]) != 1:
        report.warn("", "", "en del (PART) ska ha exakt en flik")

    tabs = {}
    for sheet in model["sheets"]:
        label = sheet["tab"]
        _validate_sheet_names(sheet, tabs, report, catalog, report_type)

        if sheet["part"]:
            if sheet["part"].lower() not in catalog.parts:
                report.warn(label, "", f"delen '{sheet['part']}' finns inte bland de kända delarna: {', '.join(p['name'] for p in catalog.parts.values())}")
            if sheet["cells"]:
                report.warn(label, "", "fliken är kopplad till en del, egna celler skrivs över av delens innehåll")
            continue

        block = None
        if sheet["block"]:
            try:
                block = parse_range(sheet["block"])
            except ValueError as error:
                report.error(label, "", f"block: {error}")

        _validate_cells(sheet, block, report, catalog, report_type)
        _validate_block(sheet, block, report, report_type)

        for permission in sheet["permission"]:
            if permission not in PERMISSIONS:
                report.error(label, "", f"okänt villkor '{permission}'. Giltiga: {', '.join(PERMISSIONS)}")

        for style in sheet["styles"]:
            try:
                parse_range(style.get("range", ""))
            except ValueError as error:
                report.error(label, "", f"styles: {error}")
            unknown = set(style) - STYLE_KEYS - {"range"}
            if unknown:
                report.error(label, style.get("range", ""), f"okända stilnycklar: {', '.join(sorted(unknown))}. Giltiga: {', '.join(sorted(STYLE_KEYS))}")
            for message in style_problems(style):
                report.error(label, style.get("range", ""), message)

        for key, px in list(sheet["columns"].items()) + list(sheet["rows"].items()):
            if not isinstance(px, (int, float)) or isinstance(px, bool) or not 1 <= px <= 2000:
                report.error(label, str(key), "bredd och höjd anges som ett tal i pixlar mellan 1 och 2000")

    return report


def _validate_sheet_names(sheet, tabs, report, catalog, report_type):
    label = sheet["tab"]
    if not sheet["name"]:
        report.error(label, "", "fliken saknar namn (name)")
    if len(sheet["name"]) > WORKSHEET_NAME_MAX:
        report.error(label, "", f"fliknamnet '{sheet['name']}' är längre än {WORKSHEET_NAME_MAX} tecken och klipps av redigeraren")
    if CODE.fullmatch(sheet["name"].strip()):
        kind, message = catalog.classify(sheet["name"].strip()[1:-1], report_type)
        if kind == "unknown":
            report.warn(label, "", f"fliknamnet {sheet['name']}: {message}")
    if len(sheet["tab"]) > TAB_NAME_MAX or TAB_FORBIDDEN & set(sheet["tab"]) or not sheet["tab"]:
        report.error(label, "", f"Excel-fliknamnet (tab) '{sheet['tab']}' får vara högst {TAB_NAME_MAX} tecken och inte innehålla [ ] : * ? / \\")
    if sheet["tab"].lower() == META_SHEET:
        report.error(label, "", f"'{META_SHEET}' är reserverat för metadatabladet")
    if sheet["tab"].lower() in tabs:
        report.error(label, "", "två flikar har samma Excel-fliknamn (tab)")
    tabs[sheet["tab"].lower()] = True


def _validate_cells(sheet, block, report, catalog, report_type):
    label = sheet["tab"]
    array_cells = []

    for (x, y), value in sorted(sheet["cells"].items(), key=lambda item: (item[0][1], item[0][0])):
        if not isinstance(value, str):
            continue
        name = cell_name(x, y)
        in_block = block is not None and block[0] <= x <= block[2] and block[1] <= y <= block[3]
        text = value.strip()

        hide_markers = HIDE.findall(text) and [m.group(0) for m in HIDE.finditer(text)] or []
        without_hide = HIDE.sub("", text)
        codes = [m.group(0) for m in CODE.finditer(without_hide)]

        for bracket in BRACKETED.findall(without_hide):
            if not CODE.fullmatch(bracket) and re.search(r"[a-z]", bracket, re.I) and ("." in bracket or "_" in bracket):
                report.warn(label, name, f"{bracket} ser ut som en kod men har fel form. En kod är [bokstav följt av a–z, 0–9, _ och .] utan mellanslag")

        for marker in hide_markers:
            key = re.sub(r"[\[\]$=!\s]", "", marker).lower()
            if "!" in marker:
                report.error(label, name, f"{marker}: döljmarkörer med ! tömmer alltid cellen. Använd [$=nyckel]")
                continue
            if key.startswith("block."):
                if not in_block:
                    report.error(label, name, f"{marker}: block-markör utanför blockytan")
                key = key[len("block."):]
            elif key.startswith("generator."):
                key = ".".join(key.split(".")[2:])
            if key not in catalog.scalars and key not in catalog.nodes and catalog.classify(key, report_type)[0] in ("unknown",):
                report.warn(label, name, f"{marker}: nyckeln finns inte i katalogen, cellen blir alltid tom om den saknas i rapporten")

        has_array = False
        for code in codes:
            inner = code[1:-1].lower()
            root, _, rest = inner.partition(".")
            data_code = inner

            if root == "block":
                if not in_block:
                    report.error(label, name, f"{code}: blockkod utanför blockytan. Sätt block på fliken så att cellen ingår")
                if rest in ("code", "name"):
                    continue
                keys = re.fullmatch(r"keys\.(\d+)", rest)
                if keys:
                    if int(keys.group(1)) < 1:
                        report.error(label, name, f"{code}: [BLOCK.KEYS.n] räknas från 1")
                    continue
                data_code = rest
            elif root == "generator":
                segments = rest.split(".")
                if len(segments) < 2:
                    report.error(label, name, f"{code}: generatorkod skrivs [generator.<kombinationskod>.<kod>]")
                    continue
                data_code = ".".join(segments[1:])
            elif in_block and root != "trans":
                report.warn(label, name, f"{code}: vanlig kod i en blockyta ger hela rapportens värde på varje rad. Skriv [block.{inner}] om värdet ska komma från kombinationen")

            kind, message = catalog.classify(data_code, report_type)
            if kind == "unknown":
                report.error(label, name, f"{code}: {message}")
            elif kind == "node":
                report.error(label, name, f"{code}: {message}")
            elif kind == "list":
                report.warn(label, name, f"{code}: {message}")
            elif message:
                report.warn(label, name, f"{code}: {message}")

            if kind == "matrix":
                if text != code:
                    report.error(label, name, f"{code}: tabellkoden måste stå ensam i cellen")
            if kind == "array":
                has_array = True
                if root in ("block", "generator"):
                    report.error(label, name, f"{code}: arraykoder (en rad per avtal) fungerar inte som block- eller generatorkod")
                elif in_block:
                    report.error(label, name, f"{code}: arraykod i en blockyta. Lägg avtalslistan på en egen flik")

        if has_array and not in_block and not re.match(r"\[(block|generator)\.", text, re.I):
            if text != codes[0] or len(codes) != 1 or hide_markers:
                report.error(label, name, "en arraykod måste stå ensam i cellen, utan text, formel eller andra koder")
            array_cells.append((x, y, name))

        if text.startswith("="):
            _validate_formula(label, name, text, codes, report, catalog, report_type)

        if in_block and text.startswith("="):
            for code in codes:
                if CELL_REF.search(code[1:-1]):
                    report.error(label, name, f"{code} i en blockformel: koden innehåller något som liknar en cellreferens (bokstäver följda av en siffra) och skrivs sönder när blocket upprepas. Lägg koden i en egen cell och låt formeln peka på cellen")
            _validate_block_formula(label, name, text, block, report)

    for x, y, name in array_cells:
        for (cx, cy), value in sheet["cells"].items():
            if cy >= y or not (isinstance(value, str) and value.startswith("=")):
                continue
            for c1, r1, c2, r2 in SUM_RANGE.findall(CODE.sub("", value)):
                if col_index(c1) <= x <= col_index(c2) and int(r1) - 1 <= y and int(r2) - 1 < y + 500:
                    report.warn(label, cell_name(cx, cy), f"formeln täcker {c1}{r1}:{c2}{r2}, men avtalslistan från {name} kan bli längre. Låt området gå långt ned, t.ex. till rad 5000")
        below = [cell_name(cx, cy) for (cx, cy), v in sheet["cells"].items() if cx == x and cy > y and str(v).strip() != ""]
        if below:
            report.error(label, name, f"arraykoden expanderas nedåt och skriver över {', '.join(sorted(below)[:5])}. Inget får stå under den i samma kolumn")
    if array_cells:
        first_row = min(y for _, y, _ in array_cells)
        rows = {y for _, y, _ in array_cells}
        if len(rows) > 1:
            report.warn(label, "", "arraykoder på flera olika rader. Lägg alla i samma rad så att avtalens värden hamnar på samma rad")
        columns = {x for x, _, _ in array_cells}
        other = sorted(cell_name(cx, cy) for (cx, cy), v in sheet["cells"].items() if cy > first_row and cx not in columns and str(v).strip() != "")
        if other:
            report.warn(label, "", f"innehåll under raden med arraykoder ({', '.join(other[:5])}) hamnar bland avtalsraderna. Flytta det ovanför eller till en egen flik")


def _validate_formula(label, name, text, codes, report, catalog, report_type):
    bare = re.sub(r'"[^"]*"', "", CODE.sub("0", text))
    if ";" in bare:
        report.error(label, name, "formeln använder semikolon mellan argument. Skriv kommatecken: =IF(A1<>0,A1,0)")
    for function in re.findall(r"([A-ZÅÄÖ][A-ZÅÄÖ.]*)\(", bare.upper()):
        if function in SWEDISH_FUNCTIONS:
            report.error(label, name, f"formeln använder det svenska funktionsnamnet {function}. Skriv {SWEDISH_FUNCTIONS[function]}")
    x, y = parse_cell(name)
    for c1, r1, c2, r2 in SUM_RANGE.findall(bare):
        if col_index(c1) <= x <= col_index(c2) and int(r1) - 1 <= y <= int(r2) - 1:
            report.error(label, name, f"formeln pekar på sin egen cell ({c1}{r1}:{c2}{r2}), en cirkelreferens")
    for code in codes:
        inner = code[1:-1].lower()
        if inner.startswith("trans.") or inner in ("block.code", "block.name"):
            report.warn(label, name, f"{code} i en formel ger text, inte ett tal. Formeln går sönder")


def _validate_block_formula(label, name, text, block, report):
    formula = CODE.sub("", text)
    for dollar_col, column, dollar_row, row in CELL_REF.findall(formula):
        if dollar_col or dollar_row:
            report.warn(label, name, "formel i block med $-referens. Radnumret förskjuts fel när blocket upprepas. Använd relativa referenser inom blocket")
            return
        if not block[1] <= int(row) - 1 <= block[3]:
            report.warn(label, name, f"formel i block pekar på rad {row} utanför blocket. Alla radnummer i formeln förskjuts när blocket upprepas")
            return


def _validate_block(sheet, block, report, report_type):
    label = sheet["tab"]
    has_block_code = any(isinstance(v, str) and re.search(r"\[\s*\$?=?\s*block\.", v, re.I) for v in sheet["cells"].values())

    if block is None:
        if has_block_code:
            report.error(label, "", "fliken har blockkoder men ingen blockyta. Ange block, t.ex. \"A3:J3\"")
        return

    x1, y1, x2, y2 = block
    if not has_block_code:
        report.warn(label, "", "blockytan innehåller inga blockkoder")
    if report_type not in BLOCK_REPORT_TYPES:
        report.warn(label, "", f"block ger bara effekt i en generatorrapport. Mallen är av typen {report_type}")

    below = sorted(cell_name(cx, cy) for (cx, cy), v in sheet["cells"].items() if cy > y2 and str(v).strip() != "")
    if below:
        report.error(label, sheet["block"], f"innehåll under blocket ({', '.join(below[:5])}) skrivs över när blocket upprepas. Blocket ska vara det sista på fliken")

    beside = sorted(cell_name(cx, cy) for (cx, cy), v in sheet["cells"].items() if y1 <= cy <= y2 and not x1 <= cx <= x2 and str(v).strip() != "")
    if beside:
        report.warn(label, sheet["block"], f"celler bredvid blocket på samma rader ({', '.join(beside[:5])}) upprepas inte med blocket")


# --------------------------------------------------------------------------
# Stilar
# --------------------------------------------------------------------------

STYLE_KEYS = {
    "bold", "size", "color", "background", "align", "valign", "font",
    "border_top", "border_bottom", "border_left", "border_right", "format",
}
BORDER_SIDES = ("left", "right", "top", "bottom")
BUILTIN_FORMATS = {"General": 0, "0": 1, "0.00": 2, "#,##0": 3, "#,##0.00": 4, "0%": 9, "0.00%": 10}


HEX_COLOR = re.compile(r"#[0-9a-fA-F]{6}")
ALIGN = ("left", "center", "right")
VALIGN = ("top", "middle", "bottom")


def style_problems(style):
    """Kontrollerar att en stilregel håller sig till det som överlever export och import."""
    problems = []
    for key in ("color", "background"):
        if key in style and not (isinstance(style[key], str) and HEX_COLOR.fullmatch(style[key])):
            problems.append(f"{key} ska vara en färg på formen #RRGGBB, inte {style[key]!r}")
    for side in BORDER_SIDES:
        value = style.get(f"border_{side}")
        if value not in (None, False, True) and not (isinstance(value, str) and HEX_COLOR.fullmatch(value)):
            problems.append(f"border_{side} ska vara true eller en färg på formen #RRGGBB, inte {value!r}")
    if "align" in style and style["align"] not in ALIGN:
        problems.append(f"align ska vara något av {', '.join(ALIGN)}")
    if "valign" in style and style["valign"] not in VALIGN:
        problems.append(f"valign ska vara något av {', '.join(VALIGN)}")
    if "size" in style and (not isinstance(style["size"], int) or isinstance(style["size"], bool) or not 6 <= style["size"] <= 72):
        problems.append("size ska vara ett heltal i pixlar, till exempel 12 eller 24")
    if "bold" in style and not isinstance(style["bold"], bool):
        problems.append("bold ska vara true eller false")
    if "format" in style and not (isinstance(style["format"], str) and style["format"].strip()):
        problems.append("format ska vara ett talformat som text, till exempel \"# ##0\"")
    if "font" in style and not (isinstance(style["font"], str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9 ]*", style["font"])):
        problems.append("font ska vara namnet på ett typsnitt, till exempel Arial")
    return problems


def _argb(color):
    color = str(color).strip().lstrip("#")
    if len(color) == 3:
        color = "".join(c * 2 for c in color)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", color):
        raise ValueError(f"ogiltig färg: {color!r} (skriv #RRGGBB)")
    return "FF" + color.upper()


def cell_styles(sheet):
    """Slår ihop stilreglerna i ordning -> {(x, y): {nyckel: värde}}."""
    merged = {}
    for rule in sheet["styles"]:
        x1, y1, x2, y2 = parse_range(rule["range"])
        props = {k: v for k, v in rule.items() if k != "range" and v not in (None, "", False)}
        for y in range(y1, y2 + 1):
            for x in range(x1, x2 + 1):
                merged.setdefault((x, y), {}).update(props)
    return merged


def excel_format(code):
    """Designerns talformat -> Excels. "# ##0" betyder tusentalsavgränsare i designern, men i
    Excel är mellanslaget ett vanligt tecken. Samma omskrivning som toExcelFormat i appens
    renderingsplugin."""
    return code.replace("# ##", "#,##")


class StyleSheet:
    """Samlar unika fonter, fyllningar, kanter och format till styles.xml."""

    def __init__(self):
        self.fonts = ['<font><sz val="12"/><name val="Arial"/></font>']
        self.fills = ['<fill><patternFill patternType="none"/></fill>', '<fill><patternFill patternType="gray125"/></fill>']
        self.borders = ["<border><left/><right/><top/><bottom/><diagonal/></border>"]
        self.formats = {}
        self.xfs = ['<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>']
        self.cache = {}

    @staticmethod
    def _index(items, xml):
        if xml not in items:
            items.append(xml)
        return items.index(xml)

    def style_id(self, props):
        if not props:
            return 0
        key = json.dumps(props, sort_keys=True)
        if key in self.cache:
            return self.cache[key]

        font = ("<font>" + ("<b/>" if props.get("bold") else "") + f'<sz val="{props.get("size", 12)}"/>'
                + (f'<color rgb="{_argb(props["color"])}"/>' if props.get("color") else "")
                + f'<name val="{escape(str(props.get("font", "Arial")))}"/></font>')
        font_id = self._index(self.fonts, font)

        fill_id = 0
        if props.get("background"):
            fill_id = self._index(self.fills, f'<fill><patternFill patternType="solid"><fgColor rgb="{_argb(props["background"])}"/><bgColor indexed="64"/></patternFill></fill>')

        border = "<border>"
        has_border = False
        for side in BORDER_SIDES:
            value = props.get(f"border_{side}")
            if value:
                has_border = True
                color = _argb(value) if isinstance(value, str) else "FF000000"
                border += f'<{side} style="thin"><color rgb="{color}"/></{side}>'
            else:
                border += f"<{side}/>"
        border += "<diagonal/></border>"
        border_id = self._index(self.borders, border) if has_border else 0

        format_id = 0
        if props.get("format"):
            code = excel_format(str(props["format"]))
            if code in BUILTIN_FORMATS:
                format_id = BUILTIN_FORMATS[code]
            else:
                format_id = self.formats.setdefault(code, 164 + len(self.formats))

        alignment = ""
        if props.get("align") or props.get("valign"):
            valign = {"middle": "center"}.get(props.get("valign"), props.get("valign"))
            alignment = "<alignment" + (f' horizontal="{props["align"]}"' if props.get("align") else "") + (f' vertical="{valign}"' if valign else "") + "/>"

        xf = (f'<xf numFmtId="{format_id}" fontId="{font_id}" fillId="{fill_id}" borderId="{border_id}" xfId="0"'
              + (' applyNumberFormat="1"' if format_id else "") + (' applyFont="1"' if font_id else "")
              + (' applyFill="1"' if fill_id else "") + (' applyBorder="1"' if border_id else "")
              + (f' applyAlignment="1">{alignment}</xf>' if alignment else "/>"))
        self.xfs.append(xf)
        self.cache[key] = len(self.xfs) - 1
        return self.cache[key]

    def xml(self):
        formats = "".join(f'<numFmt numFmtId="{i}" formatCode="{escape(code, {chr(34): "&quot;"})}"/>' for code, i in self.formats.items())
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            + (f'<numFmts count="{len(self.formats)}">{formats}</numFmts>' if self.formats else "")
            + f'<fonts count="{len(self.fonts)}">{"".join(self.fonts)}</fonts>'
            + f'<fills count="{len(self.fills)}">{"".join(self.fills)}</fills>'
            + f'<borders count="{len(self.borders)}">{"".join(self.borders)}</borders>'
            + '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            + f'<cellXfs count="{len(self.xfs)}">{"".join(self.xfs)}</cellXfs>'
            + '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles>'
            + "</styleSheet>"
        )


# --------------------------------------------------------------------------
# Skriva .xlsx
# --------------------------------------------------------------------------

# Måtten följer appens export (ReportDesignerExport), se references/formatting.md.
# Importen räknar baklänges med samma tal, så att en mall behåller sina mått.
DEFAULT_ROW_HEIGHT = 26
DEFAULT_COLUMN_WIDTH = 100
WIDTH_PER_PIXEL = 9.140625 / 64  # PhpSpreadsheet, standardtypsnitt Arial 12


def px_to_width(px):
    """Designerns kolumnbredd i pixlar -> Excels kolumnbredd i tecken."""
    return round(float(px) * WIDTH_PER_PIXEL, 4)


def px_to_points(px):
    """Designerns radhöjd skrivs rakt av som punkter: 26 i designern är 26 i Excel."""
    return round(float(px), 2)


def is_real_formula(value):
    """Formler utan koder skrivs som riktiga formler. Med koder är de inte giltig Excel och skrivs som text."""
    return isinstance(value, str) and value.startswith("=") and len(value) > 1 and "[" not in value


class SharedStrings:
    """Texter läggs i sharedStrings.xml, så att läsare som PhpSpreadsheet får rena strängar."""

    def __init__(self):
        self.index = {}

    def add(self, text):
        return self.index.setdefault(text, len(self.index))

    def xml(self):
        items = "".join(f'<si><t xml:space="preserve">{escape(text)}</t></si>' for text in self.index)
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="{len(self.index)}" uniqueCount="{len(self.index)}">{items}</sst>')


def _cell_xml(x, y, value, style_id, strings):
    ref = cell_name(x, y)
    style = f' s="{style_id}"' if style_id else ""
    if value is None or value == "":
        return f'<c r="{ref}"{style}/>' if style_id else ""
    if isinstance(value, bool):
        return f'<c r="{ref}"{style} t="b"><v>{int(value)}</v></c>'
    if isinstance(value, (int, float)):
        return f'<c r="{ref}"{style}><v>{value}</v></c>'
    text = str(value)
    if is_real_formula(text):
        return f'<c r="{ref}"{style}><f>{escape(text[1:])}</f></c>'
    return f'<c r="{ref}"{style} t="s"><v>{strings.add(text)}</v></c>'


def _expand_columns(columns):
    widths = {}
    for key, px in columns.items():
        start, _, end = str(key).partition(":")
        for index in range(col_index(start), col_index(end or start) + 1):
            widths[index] = px
    return widths


def _sheet_xml(cells, styles, style_sheet, strings, columns=None, rows=None):
    columns = _expand_columns(columns or {})
    rows = {int(k) - 1: v for k, v in (rows or {}).items()}

    xml = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           f'<sheetFormatPr defaultRowHeight="{DEFAULT_ROW_HEIGHT}" customHeight="1"/>']
    if columns:
        xml.append("<cols>" + "".join(
            f'<col min="{i + 1}" max="{i + 1}" width="{px_to_width(px)}" customWidth="1"/>' for i, px in sorted(columns.items())
        ) + "</cols>")

    xml.append("<sheetData>")
    positions = set(cells) | set(styles)
    for y in sorted({y for _, y in positions} | set(rows)):
        height = f' ht="{px_to_points(rows[y])}" customHeight="1"' if y in rows else ""
        row_cells = "".join(
            _cell_xml(x, y, cells.get((x, y)), style_sheet.style_id(styles.get((x, y))), strings)
            for x in sorted(x for x, cy in positions if cy == y)
        )
        xml.append(f'<row r="{y + 1}"{height}>{row_cells}</row>')
    xml.append("</sheetData></worksheet>")
    return "".join(xml)


def meta_cells(model):
    """Metadatabladet: det som inte har någon naturlig plats i ett Excelblad."""
    cells = {}
    rows = [
        ("format", "leasify-report-designer"),
        ("version", FORMAT_VERSION),
        ("name", model["name"]),
        ("description", model["description"]),
        ("report_type", model["report_type"]),
        ("language", model["language"]),
    ]
    for y, (key, value) in enumerate(rows):
        cells[(0, y)] = key
        cells[(1, y)] = value

    header_row = len(rows) + 1
    header = ["tab", "worksheetName", "block", *PERMISSIONS, "part"]
    for x, title in enumerate(header):
        cells[(x, header_row)] = title
    for index, sheet in enumerate(model["sheets"]):
        y = header_row + 1 + index
        values = [sheet["tab"], sheet["name"], sheet["block"] or "", *[1 if p in sheet["permission"] else "" for p in PERMISSIONS], sheet["part"] or ""]
        for x, value in enumerate(values):
            cells[(x, y)] = value
    return cells, header_row


def write_xlsx(model, path):
    style_sheet = StyleSheet()
    strings = SharedStrings()
    sheets = []
    for sheet in model["sheets"]:
        sheets.append((sheet["tab"], _sheet_xml(sheet["cells"], cell_styles(sheet), style_sheet, strings, sheet["columns"], sheet["rows"])))

    cells, header_row = meta_cells(model)
    meta_styles = {(x, header_row): {"bold": True} for x in range(4 + len(PERMISSIONS))}
    meta_styles.update({(0, y): {"bold": True} for y in range(header_row - 1)})
    sheets.append((META_SHEET, _sheet_xml(cells, meta_styles, style_sheet, strings, {"A": 180, "B": 260, "C": 110, "D:G": 130})))

    content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                     '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                     '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                     '<Default Extension="xml" ContentType="application/xml"/>'
                     '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
                     '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
                     '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
                     + "".join(f'<Override PartName="/xl/worksheets/sheet{i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(len(sheets)))
                     + "</Types>")
    root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                 '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                 '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
                 "</Relationships>")
    workbook = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
                + "".join(f'<sheet name="{escape(name, {chr(34): "&quot;"})}" sheetId="{i + 1}" r:id="rId{i + 1}"/>' for i, (name, _) in enumerate(sheets))
                + "</sheets></workbook>")
    workbook_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                     '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                     + "".join(f'<Relationship Id="rId{i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i + 1}.xml"/>' for i in range(len(sheets)))
                     + f'<Relationship Id="rId{len(sheets) + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                     + f'<Relationship Id="rId{len(sheets) + 2}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/>'
                     + "</Relationships>")

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", root_rels)
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        archive.writestr("xl/styles.xml", style_sheet.xml())
        archive.writestr("xl/sharedStrings.xml", strings.xml())
        for index, (_, xml) in enumerate(sheets):
            archive.writestr(f"xl/worksheets/sheet{index + 1}.xml", xml)


# --------------------------------------------------------------------------
# Läsa .xlsx (värden och metadata, inte stilar)
# --------------------------------------------------------------------------

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "p": "http://schemas.openxmlformats.org/package/2006/relationships",
}


def _read_sheet(archive, path, shared):
    cells = {}
    root = ET.fromstring(archive.read(path))
    for cell in root.iterfind(".//m:sheetData/m:row/m:c", NS):
        x, y = parse_cell(cell.get("r"))
        kind = cell.get("t", "n")
        formula = cell.find("m:f", NS)
        value = cell.find("m:v", NS)
        if formula is not None and formula.text:
            cells[(x, y)] = "=" + formula.text
        elif kind == "inlineStr":
            cells[(x, y)] = "".join(t.text or "" for t in cell.iterfind(".//m:t", NS))
        elif value is None or value.text is None:
            continue
        elif kind == "s":
            cells[(x, y)] = shared[int(value.text)]
        elif kind in ("str", "e"):
            cells[(x, y)] = value.text
        elif kind == "b":
            cells[(x, y)] = value.text == "1"
        else:
            number = float(value.text)
            cells[(x, y)] = int(number) if number.is_integer() else number
    return {k: v for k, v in cells.items() if v != ""}


def read_xlsx(path):
    """Läser en arbetsbok i importformatet tillbaka till en modell."""
    with zipfile.ZipFile(path) as archive:
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            for item in ET.fromstring(archive.read("xl/sharedStrings.xml")).iterfind("m:si", NS):
                shared.append("".join(t.text or "" for t in item.iterfind(".//m:t", NS)))

        rels = {rel.get("Id"): rel.get("Target") for rel in ET.fromstring(archive.read("xl/_rels/workbook.xml.rels")).iterfind("p:Relationship", NS)}
        tabs = []
        for sheet in ET.fromstring(archive.read("xl/workbook.xml")).iterfind("m:sheets/m:sheet", NS):
            target = rels[sheet.get(f"{{{NS['r']}}}id")].lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            tabs.append((sheet.get("name"), _read_sheet(archive, target, shared)))

    meta = next((cells for name, cells in tabs if name == META_SHEET), None)
    if meta is None:
        raise ValueError(f"arbetsboken saknar metadatabladet '{META_SHEET}'")

    values, table, header, header_row = {}, [], None, None
    for y in sorted({y for _, y in meta}):
        first = str(meta.get((0, y), "")).strip()
        if header is None and first == "tab":
            header_row = y
            header = {str(meta[(x, y)]).strip(): x for x, cy in meta if cy == y}
        elif header is None:
            values[first] = meta.get((1, y), "")
        elif first:
            table.append({key: meta.get((x, y), "") for key, x in header.items()})
    if header is None:
        raise ValueError(f"'{META_SHEET}' saknar fliktabellen (raden som börjar med 'tab')")
    if values.get("format") != "leasify-report-designer":
        raise ValueError(f"'{META_SHEET}' har inte format = leasify-report-designer")

    by_tab = dict(tabs)
    model = {
        "name": str(values.get("name", "")),
        "description": str(values.get("description", "")),
        "report_type": str(values.get("report_type", "")).upper(),
        "language": str(values.get("language", "")),
        "sheets": [],
    }
    for row in table:
        tab = str(row["tab"])
        if tab not in by_tab:
            raise ValueError(f"'{META_SHEET}' nämner fliken '{tab}' som inte finns i arbetsboken")
        model["sheets"].append({
            "name": str(row.get("worksheetName", "")),
            "tab": tab,
            "cells": by_tab[tab],
            "block": str(row.get("block", "")).strip() or None,
            "permission": [p for p in PERMISSIONS if str(row.get(p, "")).strip() not in ("", "0")],
            "part": str(row.get("part", "")).strip() or None,
            "columns": {}, "rows": {}, "styles": [],
        })

    listed = {sheet["tab"] for sheet in model["sheets"]}
    model["unlisted_tabs"] = [name for name, _ in tabs if name != META_SHEET and name not in listed]
    return model
