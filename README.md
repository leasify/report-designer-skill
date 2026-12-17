# report-designer-skill

En skill som lär en agent (Claude, Codex med flera) att bygga anpassade rapporter för
rapportdesignern i [Leasify](https://leasify.se). Agenten kan alla rapportkoder, vet hur de placeras
i celler och hur block fungerar, och levererar mallen som en Excel-fil i Leasifys importformat.

```
/report-designer En rapport med leasingskuld per avdelning och en avtalslista
```

## Vad som finns här

```
skills/report-designer/
  SKILL.md                    arbetsgång, kodöversikt och placeringsregler
  references/
    placement.md              hur koder, döljmarkörer, block och formler tolkas
    excel-format.md           importformatet och mallspecen (JSON)
    codes/                    alla koder per sektion med etikett och förklaring   (genererad)
    global-templates.md       de globala mallarna och delarna                     (genererad)
    templates/                cellinnehållet i varje del och mall                 (genererad)
    catalog.json              maskinläsbar katalog för valideraren                (genererad)
  scripts/
    build_xlsx.py             mallspec (JSON) -> validerad Excel-fil
    validate.py               validerar en spec eller en Excel-fil
    refresh_catalog.sh        bygger om det genererade ur Leasify App
  examples/                   färdiga mallspecar
```

Skripten kräver bara Python 3.

## Installera

**Claude Code.** I det här repot fungerar `/report-designer` direkt. För att använda skillen i andra
projekt, till exempel i appen:

```
ln -s "$(pwd)/skills/report-designer" ~/.claude/skills/report-designer
```

**Codex och andra agenter.** Skillen följer det öppna formatet med `SKILL.md`. Den är länkad till
`.agents/skills/report-designer` i repot. För att nå den överallt:

```
ln -s "$(pwd)/skills/report-designer" ~/.agents/skills/report-designer
```

Agenter utan stöd för skills läser `AGENTS.md`, som pekar på `SKILL.md`.

## Importen till Leasify

Excel-filen är tänkt att laddas upp i Leasify App och bli en mall i rapportdesignern. Den funktionen
är inte byggd. `references/excel-format.md` är version 1 av formatet och beskriver hur importen ska
läsa filen. Tills importen finns läggs mallen upp för hand efter filen.

## Hålla katalogen aktuell

Koderna, översättningarna och de globala mallarna hämtas ur en lokal Leasify App:

```
skills/report-designer/scripts/refresh_catalog.sh ~/dev/app
```

Skriptet läser bara ur appen: dto-skelettet, språkfilerna och de aktiva globala mallarna samt
Leasifys delar ur den lokala databasen. Kundmallar tas aldrig med. Granska diffen i `references/`
innan du checkar in.

## Utöka skillen

- **Ny kod eller sektion i appen:** kör `refresh_catalog.sh`. Hamnar sektionen under en ny rot,
  lägg till rubrik och språkfil överst i `scripts/build_catalog.py`.
- **Ny regel för placering:** beskriv den i `references/placement.md` och lägg en kontroll i
  `scripts/rdlib.py`.
- **Ändrat importformat:** uppdatera `references/excel-format.md`, höj `FORMAT_VERSION` i
  `scripts/rdlib.py` och anpassa `write_xlsx` och `read_xlsx`.
- **Nytt exempel:** lägg specen i `examples/` och kontrollera att den bygger utan fel.
