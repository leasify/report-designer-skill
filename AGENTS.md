# Rapportdesigner-skill för Leasify

Det här repot innehåller en skill för agenter: `skills/report-designer/`. Den bygger och granskar
anpassade rapporter (mallar) för rapportdesignern i Leasify och levererar dem som Excel-filer i
Leasifys importformat.

När uppgiften gäller rapportdesignern, rapportkoder, block eller en anpassad rapport: läs
`skills/report-designer/SKILL.md` först och följ den. Samma skill är länkad till
`.claude/skills/report-designer` och `.agents/skills/report-designer`.

## Arbeta i repot

- `skills/report-designer/SKILL.md`: arbetsgång och regler. Håll den kort, detaljer hör hemma i `references/`.
- `skills/report-designer/references/placement.md` och `excel-format.md`: skrivs för hand.
- `skills/report-designer/references/catalog.json`, `codes/`, `templates/`, `global-templates.md`:
  genereras av `scripts/refresh_catalog.sh` ur Leasify App. Redigera dem inte för hand.
- `skills/report-designer/scripts/`: bara Pythons standardbibliotek, inga beroenden.
- Ändras en regel: uppdatera både texten i `references/` och kontrollen i `scripts/rdlib.py`.

Kontrollera en ändring så här:

```
python3 skills/report-designer/scripts/build_xlsx.py skills/report-designer/examples/leasingskuld-per-kombination.json /tmp/exempel.xlsx
python3 skills/report-designer/scripts/validate.py /tmp/exempel.xlsx
```

Båda ska ge `0 fel, 0 varningar`.

Texter skrivs på svenska med å, ä och ö. Kod och identifierare är på engelska.
