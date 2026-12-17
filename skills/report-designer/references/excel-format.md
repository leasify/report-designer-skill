# Excel-formatet för import till rapportdesignern

**Version 1. Ett förslag.** Importen i Leasify App är inte byggd ännu. Det här dokumentet beskriver
filen som skillen producerar och är avsett som kontrakt för importen. När importen byggs gäller det
som faktiskt implementeras: uppdatera då den här filen och `scripts/rdlib.py`.

## Innehåll

- [Varför ett eget format](#varför-ett-eget-format)
- [Arbetsbokens uppbyggnad](#arbetsbokens-uppbyggnad)
- [Metadatabladet `_leasify`](#metadatabladet-_leasify)
- [Celler](#celler)
- [Stil och mått](#stil-och-mått)
- [Mallspecen (JSON)](#mallspecen-json)
- [Så ska importen läsa filen](#så-ska-importen-läsa-filen)
- [Öppna frågor](#öppna-frågor)

## Varför ett eget format

En mall i rapportdesignern (`ReportDesignerWorksheetData`) har uppgifter som inte ryms i ett vanligt
Excelblad:

- **Fliknamnet** är ofta en kod, `[trans.summary.title]`. Excel tillåter inte `[` och `]` i fliknamn.
- **Blockytan** är en egenskap på fliken, inte på cellerna.
- **Villkor** för när fliken visas (`ifrs`, `currency_convert`, `rkrr5`).
- **Mallens typ**, namn och språk, och kopplingar till **delar**.

De ligger därför i ett eget blad, `_leasify`. Allt annat är vanlig Excel, så filen går att öppna,
granska och ändra för hand.

## Arbetsbokens uppbyggnad

- Ett blad per flik i mallen, i mallens ordning.
- Sist bladet `_leasify` med metadata.
- Blad som inte nämns i `_leasify` importeras inte.

## Metadatabladet `_leasify`

Överst nyckel och värde, i kolumn A och B:

| A | B |
|---|---|
| `format` | `leasify-report-designer` |
| `version` | `1` |
| `name` | Mallens namn |
| `description` | Beskrivning, får vara tom |
| `report_type` | `STANDARD`, `GENERATOR`, … |
| `language` | `sv`, `en-GB`, … eller tomt. Tomt för en mall som ska fungera på alla språk. |

Efter en tom rad följer fliktabellen. Den börjar på raden där kolumn A är `tab`:

| tab | worksheetName | block | ifrs | currency_convert | rkrr5 | part |
|---|---|---|---|---|---|---|
| `summary` | `[trans.summary.title]` | | | | | |
| `Per kombination` | `Per kombination` | `A4:E4` | | | | |
| `consolidation` | `[trans.consolidation.title]` | | `1` | | | |
| `intro` | `[trans.intro.title]` | | | | | `Intro` |

- `tab`: bladets namn i arbetsboken.
- `worksheetName`: flikens namn i rapportdesignern, högst 30 tecken.
- `block`: blockytan som ett område i A1-notation, eller tomt.
- `ifrs`, `currency_convert`, `rkrr5`: `1` när villkoret gäller, annars tomt.
- `part`: namnet på en del. Då hämtas flikens innehåll från delen och bladets celler ignoreras.

Radernas ordning är flikarnas ordning i mallen.

## Celler

- **Text och koder** är textceller. `[summary.current.interest]` står som text i cellen.
- **Formler utan koder** är riktiga Excelformler: `=SUM(B3:B7)`.
- **Formler med koder** är textceller som börjar med `=`: `=[summary.current.interest]*-1`. De är inte
  giltig Excel förrän koderna är utbytta.
- **Tal** är talceller.
- Formler som pekar på koder visar `#VALUE!` när filen öppnas i Excel. Det är väntat: mallen har inga
  värden förrän en rapport genereras.
- Tomma celler utelämnas.

## Stil och mått

Stilen är vanlig Excelformatering. Det här tas med:

- typsnitt, storlek, fetstil, textfärg
- fyllnadsfärg (hel)
- vågrät och lodrät justering
- tunn kantlinje upptill, nedtill, till vänster och till höger, med färg
- talformat
- kolumnbredd och radhöjd

Designern mäter i pixlar. `build_xlsx.py` räknar om: kolumnbredd i tecken = (px − 5) / 7, radhöjd i
punkter = px × 0,75. Omräkningen är ungefärlig. En kolumn på 360 px läses tillbaka som cirka 355 px.

## Mallspecen (JSON)

Specen är det agenten skriver. `scripts/build_xlsx.py` gör om den till en arbetsbok.

```json
{
  "name": "Leasingskuld per kombination",
  "description": "Valfri beskrivning",
  "report_type": "GENERATOR",
  "language": "sv",
  "sheets": [
    {
      "name": "Per kombination",
      "tab": "Per kombination",
      "block": "A4:E4",
      "permission": ["ifrs"],
      "columns": { "A": 160, "B": 300, "C:E": 155 },
      "rows": { "1": 60 },
      "data": [
        ["Per kombination", "", "[trans.consolidation.access_rights]"],
        ["Summa", "", "=SUM(C4:C1000)"],
        [],
        ["[block.code]", "[block.name]", "[block.consolidation.group.current.access_rights]"]
      ],
      "cells": { "G1": "[report.date]" },
      "styles": [
        { "range": "A1:E1", "size": 24, "color": "#ffffff", "background": "#4E758D" },
        { "range": "C2:E4", "align": "right", "format": "# ##0" }
      ]
    },
    { "name": "[trans.intro.title]", "part": "Intro" }
  ]
}
```

Mallen:

| Nyckel | Krav | Betydelse |
|---|---|---|
| `name` | ja | Mallens namn |
| `description` | nej | Beskrivning |
| `report_type` | ja | En av typerna i `placement.md` |
| `language` | nej | Mallens språk som språkkod. Utelämna för en mall med `[trans.*]` som ska fungera på alla språk. |
| `sheets` | ja | Flikarna i ordning |

Varje flik:

| Nyckel | Krav | Betydelse |
|---|---|---|
| `name` | ja | Fliknamnet i designern, högst 30 tecken. Får vara en kod. |
| `tab` | nej | Bladets namn i Excel, högst 31 tecken utan `[ ] : * ? / \`. Utelämnas det härleds namnet: ett vanligt fliknamn används som det är, `[trans.summary.title]` blir `summary` och `[trans.summary.note.leasing]` blir `summary_note_leasing`. Krockar två namn får det senare `_2`. |
| `data` | nej | Rader med celler från A1. `""` eller `null` är en tom cell, `[]` en tom rad. |
| `cells` | nej | Enskilda celler per adress. Läggs ovanpå `data`. |
| `block` | nej | Blockytan, till exempel `"A4:E4"`. |
| `permission` | nej | Lista med villkor: `"ifrs"`, `"currency_convert"`, `"rkrr5"`. |
| `part` | nej | Namnet på en del. Fliken får då inga egna celler. |
| `columns` | nej | Kolumnbredd i pixlar per kolumn eller intervall: `{"A": 300, "B:D": 155}`. |
| `rows` | nej | Radhöjd i pixlar per radnummer: `{"1": 60}`. |
| `styles` | nej | Stilregler i ordning. Senare regler vinner över tidigare för samma cell. |

Stilregler:

| Nyckel | Värde |
|---|---|
| `range` | Cell eller område: `"A1"`, `"B2:D40"` |
| `bold` | `true` |
| `size` | Textstorlek i px, till exempel `24` |
| `font` | Typsnitt, standard Arial |
| `color`, `background` | `"#RRGGBB"` |
| `align` | `"left"`, `"center"`, `"right"` |
| `valign` | `"top"`, `"middle"`, `"bottom"` |
| `border_top`, `border_bottom`, `border_left`, `border_right` | `true` (svart) eller en färg `"#RRGGBB"` |
| `format` | Talformat: `"# ##0"`, `"# ##0.00"`, `"0.0%"` |

## Så ska importen läsa filen

För den som bygger importen i Leasify App. Målet är en `ReportDesignerSpreadsheetData`.

1. Läs `_leasify`. Avvisa filen om `format` inte är `leasify-report-designer` eller om `version` är
   högre än den importen kan.
2. Skapa en `ReportDesigner` med `name`, `description`, `report_type` och `language`. Bolag och ägare
   kommer från den inloggade användaren. Importen sätter aldrig `is_global`.
3. För varje rad i fliktabellen, i ordning, skapa en `ReportDesignerWorksheetData`:
   - `worksheetName` från kolumnen med samma namn.
   - `data`: bladets celler som ett rektangulärt rutnät. Formler som strängen `"=" + formeln`, text
     och koder som strängar, tal som tal. **Alla rader ska vara lika breda**: parsern jämför
     blockytans högerkant mot varje rads längd och hoppar annars över blocket.
   - `blockStartX1`, `blockStartY1`, `blockStartX2`, `blockStartY2`: ur `block`, omräknat till
     0-baserade index. `A4:E4` blir X1 = 0, Y1 = 3, X2 = 4, Y2 = 3. Rutnätet måste nå minst till
     blockets sista rad och kolumn.
   - `permission`: `['ifrs' => true]` och så vidare för kolumner med `1`.
   - `partRef`: slå upp delen på namn bland de delar bolaget får använda och sätt `designerId`,
     `worksheetId` och `worksheetName`. Saknas delen: avvisa importen med ett tydligt fel.
   - `style`: per cell en CSS-sträng med `font-weight`, `font-size`, `font-family`, `color`,
     `background-color`, `text-align`, `vertical-align` och `border-*`. Det är egenskaperna
     `ReportDesignerExport::setStyles` kan skriva tillbaka.
   - `cells`: `customFormat` från cellens talformat, och `customType: 'number'` när formatet är ett
     talformat.
   - `columns` och `rows`: bredd och höjd i pixlar.
4. Validera innan något sparas: samma kontroller som `scripts/validate.py`.
5. Spara som ett utkast som användaren öppnar i rapportdesignern. Importen ska inte ersätta en
   befintlig mall utan att användaren väljer det.

## Öppna frågor

- **Formler mellan flikar.** I filen pekar en formel på bladets Excelnamn (`='summary'!B4`), i
  designern på flikens namn. Importen behöver skriva om referensen från `tab` till `worksheetName`.
  Tills det är bestämt: undvik formler mellan flikar, eller ge fliken ett namn utan kod så att `tab`
  och `worksheetName` är lika.
- **Låsta rader och kolumner** (`freezeRows`, `freezeColumns`) ingår inte i version 1.
- **Bilder**, till exempel logotypen i den globala Intro-fliken, ingår inte. Koppla fliken till delen
  Intro i stället.
- **Uppdatera en befintlig mall** genom import är inte beskrivet. Version 1 skapar alltid en ny mall.
- **Måtten** räknas om mellan pixlar och Excels enheter. Importen bör använda samma formler baklänges
  så att en mall som exporteras och importeras igen inte ändrar bredd.
