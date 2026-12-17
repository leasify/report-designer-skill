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

## Usage

Describe the report you want. The agent looks up the codes, writes a template spec and builds the
file:

```
python3 skills/report-designer/scripts/build_xlsx.py my-report.json my-report.xlsx
```

The spec is validated against the code catalog and the placement rules first. No file is written
while there are errors. To check a file that was edited by hand in Excel:

```
python3 skills/report-designer/scripts/validate.py my-report.xlsx
```

## Importing into Leasify

The Excel file is meant to be uploaded to Leasify App and become a template in the report designer.
That feature is not built yet. `references/excel-format.md` is version 1 of the format and describes
how the import should read the file. Until the import exists, the template is set up by hand from the
file.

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
