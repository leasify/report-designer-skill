# report-designer-skill

A skill that teaches an agent (Claude, Codex and others) to build custom reports for the report
designer in [Leasify](https://leasify.se). The agent knows every report code, how codes are placed in
cells and how blocks work, and delivers the template as an Excel file in Leasify's import format.

```
/report-designer A report with lease liability per department and a list of contracts
```

The skill itself is written in Swedish, since it is used by Leasify's Swedish-speaking team. Codes,
scripts and identifiers are in English.

## What is in here

```
skills/report-designer/
  SKILL.md                    workflow, code overview and placement rules
  references/
    placement.md              how codes, hide markers, blocks and formulas are interpreted
    excel-format.md           the import format and the template spec (JSON)
    codes/                    every code per section, with label and explanation   (generated)
    global-templates.md       the global templates and shared parts                (generated)
    templates/                cell contents of each part and template              (generated)
    catalog.json              machine-readable catalog used by the validator       (generated)
  scripts/
    build_xlsx.py             template spec (JSON) -> validated Excel file
    validate.py               validates a spec or an Excel file
    refresh_catalog.sh        rebuilds the generated files from Leasify App
  examples/                   ready-made template specs
```

The scripts only need Python 3.

## Install

**Claude Code.** Inside this repository `/report-designer` works out of the box. To use the skill in
other projects:

```
ln -s "$(pwd)/skills/report-designer" ~/.claude/skills/report-designer
```

**Codex and other agents.** The skill follows the open `SKILL.md` format and is linked to
`.agents/skills/report-designer` in the repository. To make it available everywhere:

```
ln -s "$(pwd)/skills/report-designer" ~/.agents/skills/report-designer
```

Agents without skill support read `AGENTS.md`, which points to `SKILL.md`.

## How to use it

```mermaid
flowchart LR
    A["You describe<br/>the report"] --> B["Agent looks up<br/>the codes"]
    B --> C["Agent writes a<br/>template spec (JSON)"]
    C --> D{"build_xlsx.py<br/>validates"}
    D -- "errors" --> C
    D -- "0 errors" --> E["Excel file<br/>(.xlsx)"]
    E --> F["Import into<br/>Leasify App"]
    F --> G["Template in the<br/>report designer"]

    style F stroke-dasharray: 5 5
    style G stroke-dasharray: 5 5
```

The dashed steps are the import into Leasify App, which is under development. See
[Importing into Leasify](#importing-into-leasify).

### 1. Ask for a report

Start the skill and describe what the report should show, in your own words:

```
/report-designer A standard report with a lease liability note: payments within 1 year,
1-2 years and so on, with previous period, change and current period. Add a second sheet
with all contracts and their long-term debt.
```

The more of this you say up front, the fewer questions you get back:

| The agent needs to know | Example |
|---|---|
| Report type | Standard, currency, generator, RKR R5, forecast |
| Which values | "Right-of-use asset and lease liability", "interest and depreciation" |
| Which periods | Current, comparison, change |
| What a row is | A total, one row per contract, or one row per combination (a block) |
| Language | One language, or translated labels that work in all of them |

You can also hand it an existing template and ask it to review, explain or change it.

### 2. The agent builds the template

The agent never guesses a code. It looks every value up in the catalog, writes a template spec and
runs it through the validator. A finished sheet looks like this, here with one block that repeats
once per combination in a generator report:

| | A | B | C | D |
|---|---|---|---|---|
| **1** | Per combination | | `[trans.consolidation.access_rights]` | `[trans.consolidation.long_term_debt]` |
| **2** | Total | | `=SUM(C4:C1000)` | `=SUM(D4:D1000)` |
| **3** | | | | |
| **4** | `[block.code]` | `[block.name]` | `[block.consolidation.group.current.access_rights]` | `[block.consolidation.group.current.long_term_debt]` |

Row 4 is the block. When the report is generated it becomes one row per combination, and the totals
on row 2 sit above it because the block grows downwards:

```mermaid
flowchart LR
    subgraph T["Template"]
        direction TB
        t1["Row 1: headings"] --- t2["Row 2: totals"] --- t4["Row 4: block"]
    end
    subgraph R["Generated report"]
        direction TB
        r1["Row 1: headings"] --- r2["Row 2: totals"] --- r4["Row 4: Cars, Stockholm"] --- r5["Row 5: Cars, Gothenburg"] --- r6["Row 6: Premises, Stockholm"] --- r7["..."]
    end
    T -- "one row per combination" --> R
```

### 3. You get an Excel file

You receive the `.xlsx`, the spec it was built from and a short summary of sheets, values and
assumptions. The workbook is ordinary Excel, so you can open it, review it and adjust it by hand:

```mermaid
flowchart TB
    W["my-report.xlsx"] --> S1["Sheet: Overview<br/>text, codes, formulas, formatting"]
    W --> S2["Sheet: Per combination<br/>contains the block"]
    W --> S3["Sheet: contracts<br/>one row per contract"]
    W --> M["Sheet: _leasify<br/>name, report type, language<br/>and per sheet: name, block area, visibility, shared part"]
```

The `_leasify` sheet holds what a plain worksheet cannot: sheet names that are codes, the block area,
when a sheet is visible and which report type the template is for.

Cells that point at codes show `#VALUE!` in Excel. That is expected: the template has no values
until a report is generated.

### 4. Check a file you edited

If you change the workbook in Excel, validate it before importing:

```
python3 skills/report-designer/scripts/validate.py my-report.xlsx
```

To rebuild from a spec yourself:

```
python3 skills/report-designer/scripts/build_xlsx.py my-report.json my-report.xlsx
```

No file is written while there are errors. Typical findings:

```
FEL      Overview B4: [summary.current.intrest]: okänd kod, menade du: [summary.current.interest]
FEL      Per combination A4:E4: innehåll under blocket (A6) skrivs över när blocket upprepas
VARNING  contracts E2: formeln täcker E3:E3, men avtalslistan från E3 kan bli längre
```

`FEL` is an error and must be fixed. `VARNING` is a warning to consider.

## The codes at a glance

| Kind | Example | Result |
|---|---|---|
| Value | `[summary.current.interest]` | A single value. Several codes and text can share a cell. |
| List | `[contracts.name]` | One row per contract, downwards from the cell. |
| Block | `[block.consolidation.group.current.interest]` | The block area repeats once per combination. |
| Generator | `[generator.A3K7TBILV1.summary.current.interest]` | The value for one specific combination. |
| Translation | `[trans.summary.interest]` | The label in the report's language. |
| Hide marker | `[$=report.currency]` | Empties the cell when the key has no value. |

The full catalog, with labels in Swedish and English and an explanation of each field, is in
[`skills/report-designer/references/codes/`](skills/report-designer/references/codes/).

## Importing into Leasify

**Status: in development.** The import and update routine is being built in Leasify App, in its own
worktree, and is not released yet.

| Step | Status |
|---|---|
| Build and validate the Excel file with this skill | Works today |
| Upload the file in Leasify App and get a template in the report designer | In development |
| Update an existing template from a new file | In development |

Until the routine is released, the template is set up by hand in the report designer from the file.

[`references/excel-format.md`](skills/report-designer/references/excel-format.md) is version 1 of
the format and describes how the import should read the file. The format may change while the import
is being built. When it does, the document and `scripts/rdlib.py` are updated to match.

## Keeping the catalog up to date

Codes, translations and global templates are read from a local Leasify App:

```
skills/report-designer/scripts/refresh_catalog.sh ~/dev/app
```

The script only reads from the app: the DTO skeleton, the language files, the active global templates
and Leasify's shared parts in the local database. Customer templates are never included. Review the
diff in `references/` before committing.

## Extending the skill

- **New code or section in the app:** run `refresh_catalog.sh`. If the section has a new root, add
  its title and language file at the top of `scripts/build_catalog.py`.
- **New placement rule:** describe it in `references/placement.md` and add a check in
  `scripts/rdlib.py`.
- **Changed import format:** update `references/excel-format.md`, bump `FORMAT_VERSION` in
  `scripts/rdlib.py` and adjust `write_xlsx` and `read_xlsx`.
- **New example:** add the spec to `examples/` and make sure it builds without errors.
