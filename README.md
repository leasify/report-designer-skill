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
    formatting.md             how appearance maps between the designer and Excel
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

The scripts only need Python 3. `tools/package.py` packs the skill into `dist/report-designer.zip`.

## Install

The skill is made for Leasify's accounting team, working in the Claude and ChatGPT desktop apps. Both
run the skill's scripts in their own cloud sandbox, so nothing has to be installed on your computer
and it works the same on Windows and Mac.

**Download:** [`dist/report-designer.zip`](https://github.com/leasify/report-designer-skill/raw/main/dist/report-designer.zip)

```mermaid
flowchart LR
    Z["report-designer.zip"] --> C["Claude desktop<br/>Settings, Capabilities, Skills"]
    Z --> O["ChatGPT desktop<br/>a Project with the zip as a file"]
    C --> U["Ask for a report"]
    O --> U
```

### Claude desktop app

1. Download `report-designer.zip`. Do not unpack it.
2. Open **Settings** and go to **Capabilities**. Make sure code execution and file creation is turned
   on.
3. Under **Skills**, choose to upload a skill and pick the zip file.
4. Start a new chat and type `/report-designer`, or just describe the report. Claude picks the skill
   up when the request is about the report designer.

On a Team or Enterprise plan an owner can add the skill once for the whole organization instead.

### ChatGPT desktop app

ChatGPT has no upload for skills in this format, so the skill is added as a file in a project:

1. Create a **Project** called for example *Report designer*.
2. Add `report-designer.zip` to the project files.
3. Paste this into the project instructions:

   ```
   The file report-designer.zip is a skill for building report templates for Leasify.
   When I ask for a report: unzip the file, read report-designer/SKILL.md and follow it.
   Build the Excel file with the scripts in the zip and give it to me as a download.
   Answer in Swedish.
   ```

4. Start a chat in the project and describe the report.

This setup has not been tested yet. The scripts only need Python 3, which ChatGPT's data analysis
tool provides.

### Updating

When the skill changes, download the zip again and replace the old one: remove and re-upload the
skill in Claude, or replace the file in the ChatGPT project.

### For developers

In a clone of this repository `/report-designer` works in Claude Code out of the box, and Codex finds
it through `.agents/skills/`. Those two entries are symbolic links to `skills/report-designer`. On
Windows, clone with `git clone -c core.symlinks=true` and developer mode enabled, or copy the folder
instead:

```
cp -r skills/report-designer ~/.claude/skills/report-designer
```

After changing the skill, rebuild the zip with `python3 tools/package.py` and commit it.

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

If you change the workbook in Excel, upload it to the chat and ask the agent to validate it before it
is imported:

```
/report-designer Check this file, I moved the totals row and added a column
```

The agent runs the validator and explains what it found. Typical findings:

```
FEL      Overview B4: [summary.current.intrest]: okänd kod, menade du: [summary.current.interest]
FEL      Per combination A4:E4: innehåll under blocket (A6) skrivs över när blocket upprepas
VARNING  contracts E2: formeln täcker E3:E3, men avtalslistan från E3 kan bli längre
```

`FEL` is an error and must be fixed. `VARNING` is a warning to consider. The agent fixes errors
itself when it builds a template, so you normally only see them when checking a file of your own.

Developers can run the same scripts directly:

```
python3 skills/report-designer/scripts/build_xlsx.py my-report.json my-report.xlsx
python3 skills/report-designer/scripts/validate.py my-report.xlsx
```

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

Further ahead, the plan is for the skill to work over MCP, connected directly to Leasify App. That
work has not started.

## Keeping the catalog up to date

This is for the maintainer of the skill, not for its users. Codes, translations and global templates
are read from a local Leasify App:

```
skills/report-designer/scripts/refresh_catalog.sh ~/dev/app
```

The script only reads from the app: the DTO skeleton, the language files, the active global templates
and Leasify's shared parts in the local database. Customer templates are never included. Review the
diff in `references/`, rebuild the zip with `python3 tools/package.py` and commit both.

## Extending the skill

- **New code or section in the app:** run `refresh_catalog.sh`. If the section has a new root, add
  its title and language file at the top of `scripts/build_catalog.py`.
- **New placement rule:** describe it in `references/placement.md` and add a check in
  `scripts/rdlib.py`.
- **Changed import format:** update `references/excel-format.md`, bump `FORMAT_VERSION` in
  `scripts/rdlib.py` and adjust `write_xlsx` and `read_xlsx`.
- **New example:** add the spec to `examples/` and make sure it builds without errors.
