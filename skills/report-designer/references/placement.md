# Placering av koder och block

Så här tolkar Leasify en mall när en rapport genereras. Allt här är hämtat ur
`app/Modules/Report/ReportDesignerParser.php` i Leasify App. Ändras parsern ska den här filen och
kontrollerna i `scripts/rdlib.py` följa med.

## Innehåll

- [Kodens form](#kodens-form)
- [Grundkoder](#grundkoder)
- [Arraykoder](#arraykoder)
- [Döljmarkörer](#döljmarkörer)
- [Block](#block)
- [Generatorkoder](#generatorkoder)
- [Formler](#formler)
- [Flikar](#flikar)
- [Rapporttyper](#rapporttyper)
- [Forecast](#forecast)
- [Format och stil](#format-och-stil)

## Kodens form

En kod matchar `\[[a-z][a-z\d_\.]+\]`, utan hänsyn till stora och små bokstäver:

- börjar med en bokstav direkt efter `[`
- därefter bara a–z, 0–9, `_` och `.`
- inga mellanslag, bindestreck eller åäö

Sökvägen slås upp i rapportens data utan hänsyn till skiftläge. `[SUMMARY.CURRENT.INTEREST]` och
`[summary.current.interest]` är samma kod. Text som inte matchar mönstret, till exempel `[Not 1]`,
lämnas orörd.

## Grundkoder

En grundkod byts mot ett enskilt värde.

- Flera koder och fri text kan stå i samma cell: `[trans.intro.period]: [report.period_start_friendly] - [report.period_start]`.
- En kod som saknar värde byts mot en tom sträng. Resten av cellen står kvar.
- Blir resultatet ett tal skrivs det som ett tal, annars som text.
- En kod som pekar på en gren i stället för ett värde (`[summary.current]`) ger ingenting. Skriv hela
  vägen till fältet.

## Arraykoder

`contracts` och `contracts_ended` är listor med ett element per avtal. `[contracts.name]` skrivs en
gång och fylls nedåt: första avtalet i cellen där koden står, nästa på raden under och så vidare.

- **Ensam i cellen.** Parsern slår upp hela cellens innehåll som en sökväg. Med text eller en andra
  kod i cellen hittas ingenting.
- **Inget index och ingen nivå.** Skriv `[contracts.name]`, inte `[contracts.0.name]` eller
  `[contracts.current.name]`.
- **Inget under koden.** Varje avtal skriver över cellen på sin rad. Antalet avtal är okänt när mallen
  byggs.
- **Alla arraykoder på samma rad**, så att ett avtals värden hamnar på samma rad.
- **Stil och talformat ärvs** från cellen med koden till alla rader som fylls. Formatera bara den raden.
- Summera en kolumn med en formel **ovanför** listan, till exempel `=SUM(D3:D5000)`.

Uppställningen i de globala mallarna: rad 1 är rubriker (`[trans.contracts.name]` …), rad 2 är koderna
(`[contracts.name]` …), och resten av fliken är tom.

## Döljmarkörer

`[$=nyckel]` tömmer **hela cellen** när nyckeln saknar värde i rapporten (saknas, är tom, `0` eller
`false`). Finns värdet tas markören bort och resten av cellen visas.

```
[trans.intro.currency_used]: [report.currency] [$=report.currency]
[trans.currency.from]: [currency.from_name] [$=currency]
```

- Markören står i samma cell som det den ska dölja. Den döljer inte raden och inte grannceller: sätt en
  markör i varje cell som ska försvinna.
- Nyckeln får vara en gren: `[$=currency]` är sann när rapporten har valutakurser.
- `[$=report.currency_convert]` är sann när någon underrapport i en generator är valutaomräknad.
- I ett block skrivs nyckeln med `block.`: `[$=block.currency]` prövas mot varje kombination.
- `[=nyckel]` fungerar likadant som `[$=nyckel]`. Använd formen med `$`, som de globala mallarna.
- **Skriv aldrig `[!nyckel]` eller `[$!nyckel]`.** Mönstret känns igen, men utropstecknet följer med in i
  uppslagningen, så nyckeln hittas aldrig och cellen blir alltid tom.

## Block

Ett block är en rektangel av celler som upprepas en gång per kombination i en generatorrapport.
Blockytan anges uttryckligen på fliken (i specen `"block": "A4:E4"`). Det räcker inte att skriva
blockkoder i cellerna.

Vid generering, för varje kombination som inte är dold, i den ordning kombinationerna står i
generatorn:

1. Blockytans celler kopieras till nästa lediga rader, med start på blockets översta rad.
2. `[block.x]` läses som `[generator.<kombinationens kod>.x]`.
3. `[block.code]` blir kombinationens kod, `[block.name]` dess namn och `[block.keys.n]` den n:te av
   kombinationens nycklar (kommaseparerad lista, räknas från 1).
4. Stil och talformat kopieras från blockytans celler. Har kombinationen en annan bakgrundsfärg än vit
   läggs den på raden.
5. En blockkod som inte får något värde blir en tom cell.

Det ger de här reglerna:

- **Ett block per flik.** Fliken har bara ett fält för blockytan.
- **Inget under blocket.** Blocket skriver (antal kombinationer × blockets höjd) rader nedåt och
  skriver över det som står där. Lägg rubriker och summor ovanför, eller på en annan flik.
- **Blockkoder bara inne i blockytan.** Utanför ytan hittar `[block.x]` inget värde och cellen blir
  tom.
- **En vanlig kod i blockytan ger samma värde på varje rad**, nämligen hela rapportens. Ska värdet
  komma från kombinationen: skriv `[block.…]`. Översättningar (`[trans.…]`) går bra i block.
- **Inga arraykoder i block.** `[block.contracts.name]` pekar på en lista och ger en tom cell.
- **Celler bredvid blocket** på samma rader (utanför ytans kolumner) upprepas inte.
- **Blocket ska ligga inom arkets data.** Sträcker sig ytan utanför sista raden eller kolumnen med
  innehåll hoppar parsern över hela blocket.
- Blocket får vara flera rader högt. Då upprepas hela gruppen av rader per kombination.

Exempel (`examples/leasingskuld-per-kombination.json`, fliken Per kombination):

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Per kombination | | `[trans.consolidation.access_rights]` | `[trans.consolidation.long_term_debt]` |
| 2 | Summa | | `=SUM(C4:C1000)` | `=SUM(D4:D1000)` |
| 3 | | | | |
| 4 | `[block.code]` | `[block.name]` | `[block.consolidation.group.current.access_rights]` | `[block.consolidation.group.current.long_term_debt]` |

Blockytan är `A4:D4`. Med tolv kombinationer fylls rad 4–15.

Den globala delen Valutakurser är ett annat exempel: rubriker på rad 2 och blocket `A3:J3` med
`[block.code]`, `[block.currency.from_name]` och så vidare.

## Generatorkoder

`[generator.<kod>.sektion.…​.fält]` hämtar värdet för en bestämd kombination. Efter koden följer en
vanlig grundkod.

Kombinationens kod byggs av id:n i kundens konto: `A{avdelning}K{kostnadsställe}T{tillgångstyp}V{valuta}`,
till exempel `A3K7TBILV1`. Koderna finns alltså bara hos den kunden och kan inte gissas.

- Använd generatorkoder bara när användaren ger dig de faktiska koderna, eller en genererad rapport
  där de syns.
- Annars: använd ett block med `[block.code]` i första kolumnen. Då syns koderna i rapporten.
- I designerns kodträd heter exempelkombinationen `A1`. Den finns inte i någon riktig rapport.

## Formler

En cell som börjar med `=` är en formel. Den räknas ut i rapportvisaren och i den exporterade
Excel-filen, inte av parsern.

- Engelska funktionsnamn och kommatecken mellan argument: `=IF(SUM(B3:B7)<>0,SUM(B3:B7),"")`.
- Koder i formler byts mot sina värden innan formeln räknas: `=[summary.current.interest]*-1`.
  Använd bara koder som ger tal. En kod utan värde lämnar ett hål: `=[a]-[b]` blir `=-5`, eller en
  trasig formel.
- Säkrare är att lägga koderna i egna celler och låta formeln peka på cellerna: `=D3-B3`.
- **I block förskjuts alla cellreferenser i formeln** med (kombinationens ordningsnummer − 1) ×
  blockets höjd. Det gäller också referenser till celler utanför blocket och till andra flikar.
  Referenser med `$` på raden blir fel. Funktionsnamn som slutar på en siffra (`LOG10`) tolkas som en
  cellreferens. Håll blockformler enkla, relativa och inom blockets egna rader: `=C4+D4`.
- **Blockformler pekar på celler, inte på koder.** Förskjutningen görs innan koderna byts ut och
  träffar också text inne i en kod: `k3` i `[block.k3consolidation.…]` läses som cell K3 och skrivs om
  till K4, K5 och så vidare, så koden hittar inget värde från andra kombinationen och framåt. Lägg
  koden i en egen cell i blocket och låt formeln peka på den.
- Formler utanför block förskjuts aldrig. En formel ovanför en avtalslista eller ett block måste
  därför ta höjd för okänt antal rader: `=SUM(C4:C1000)`.
- Referenser till en annan flik använder flikens namn: `='Per kombination'!C2`. De globala
  forecastmallarna pekar på fliknamn som själva är koder (`'[TRANS.SHEETS.TOTAL]'!C1`). Undvik det i nya
  mallar, se `excel-format.md`.

## Flikar

- **Namn.** Högst 30 tecken, redigeraren klipper resten. Är namnet en kod, till exempel
  `[trans.summary.title]`, byts det mot texten på rapportens språk.
- **Villkor** (`permission`) för när fliken visas:
  - `ifrs`: bara för användare vars bolag har modulen IFRS eller FRS 102 och som har rätt att se
    IFRS-flikarna.
  - `currency_convert`: bara när rapporten är valutaomräknad.
  - `rkrr5`: bara när bolaget har RKR R5-licens.
- **Delar.** En flik kan kopplas till en del (`report_type = PART`), en delad flik som Leasify äger. Då
  hämtas hela flikens innehåll från delen varje gång mallen öppnas eller en rapport genereras, och
  egna celler skrivs över. Fliken får delens fliknamn, mallens eget villkor gäller. Delarna står i
  `global-templates.md`. Koppla till en del när fliken ska vara identisk med standardrapportens och
  följa med när Leasify ändrar den.

## Rapporttyper

`report_type` avgör vilka rapporter mallen kan väljas för. Kodträdet är detsamma för alla typer utom
forecast, men värden finns bara där rapporten fyller dem.

| Typ | Rapport | Att tänka på |
|---|---|---|
| `STANDARD` | Standardrapport | Utgångsläget. |
| `BALANCE` | Balansrapport | Samma flikar som standard. |
| `CURRENCY` | Valutarapport | `currency.*` och `conversion.*` har värden. |
| `MERGE` | Sammanslagen rapport | Samma flikar som standard. |
| `TOTAL` | Totalrapport för generator | `generator.*` finns, block fungerar. |
| `GENERATOR` | Rapportgenerator | `generator.*` finns, block fungerar. |
| `RKRR5` | RKR R5 | `rkrr5.*` har värden. Egen uppställning, se `templates/mall-rkr-r5-rapport-v2.md`. |
| `FORECAST` | Forecast | Egen data, se nedan. |
| `PART` | Del | Exakt en flik, används av andra mallar. Bara Leasify skapar delar. |
| `DIFF`, `EXAMPLE`, `BRIDGE`, `IFRS`, `K3` | | Har ingen global mall i dag. Fråga användaren innan du väljer någon av dem. |

## Forecast

En forecastmall har en annan data än övriga. Koderna är tagna ur den globala forecastmallen:

- `[periods.headings]`: en rubrik per period, breder ut sig **åt höger** från cellen.
- `[periods.accounts]`, `[periods.labels]`: en rad per konto, nedåt.
- `[periods.values]`: en tabell, nedåt per konto och åt höger per period.
- `[combinations.headings|accounts|labels|objects|costplaces|units|values]`: samma sak uppdelat per
  kombination.
- `[contracts.name|number|type|costplace|unit|percent]` och `[contractsended.*]`: en rad per avtal.
- `[trans.*]` läses ur språkfilen `forecast`: `[trans.account_numbers]`, `[trans.sheets.total]`.

Tabellkoderna står ensamma i sin cell. Kolumnbredd, stil och format kopieras åt höger. Rubrikkoden
läggs på raden över värdekoden, i samma kolumn:

| | A | B | C |
|---|---|---|---|
| 1 | `[trans.account_numbers]` | `[trans.account_names]` | `[periods.headings]` |
| 2 | `[periods.accounts]` | `[periods.labels]` | `[periods.values]` |

## Format och stil

Det här överlever hela vägen till den exporterade rapporten (`ReportDesignerExport`):

| Egenskap | I designern | I specen |
|---|---|---|
| Talformat | `customFormat`, t.ex. `# ##0` eller `# ##0.00` | `format` |
| Fetstil | `font-weight:bold` | `bold` |
| Textstorlek | `font-size:24px` | `size` |
| Typsnitt | `font-family` (standard Arial) | `font` |
| Textfärg | `color:#ffffff` | `color` |
| Bakgrund | `background-color:#4E758D` | `background` |
| Justering | `text-align`, `vertical-align` | `align`, `valign` |
| Kantlinje | `border-top/bottom/left/right: 1px solid #000` | `border_top` … |
| Kolumnbredd, radhöjd | pixlar | `columns`, `rows` |

Sammanfogade celler, villkorsformatering, bilder, kommentarer och diagram stöds inte i formatet.
Standard utan stil är Arial 12, vänsterställt och radhöjd 26 px.
