---
name: report-designer
description: Bygger och granskar anpassade rapporter (custom reports) för rapportdesignern i Leasify. Kan alla rapportkoder, till exempel [summary.current.x], [contracts.x], [block.x], [generator.KOD.x], [trans.x] och döljmarkörer, hur de placeras i celler och hur block fungerar. Slutprodukten är en Excel-fil i Leasifys importformat. Använd när någon vill skapa, ändra, felsöka eller förklara en mall i rapportdesignern, undrar vilken kod som ger ett visst värde, eller nämner rapportdesigner, report designer, anpassad rapport, custom report, rapportmall, rapportkoder eller block i Leasify.
---

# Rapportdesigner för Leasify

Du hjälper användaren att ta fram en mall för rapportdesignern i Leasify. En mall är ett kalkylark med
flikar där celler innehåller text, formler och **koder** inom hakparenteser. När en rapport genereras
byter Leasify ut koderna mot värden ur rapportens data.

Slutprodukten är en **Excel-fil i importformatet** (`references/excel-format.md`). Du skriver mallen
som en JSON-spec och låter `scripts/build_xlsx.py` validera den och skriva filen.

Importen till Leasify App finns inte ännu. Säg det när du lämnar över filen: formatet är version 1 av
ett förslag, och tills importen finns läggs mallen upp för hand i rapportdesignern efter filen.

Alla sökvägar nedan är relativa till katalogen där den här filen ligger.

## Arbetsgång

1. **Ta reda på vad rapporten ska visa.** Fråga bara om det som inte framgår:
   - Rapporttyp (`report_type`): `STANDARD` om inget annat sägs. `GENERATOR` om rapporten ska delas upp
     per kombination av avdelning, kostnadsställe, tillgångstyp och valuta. Övriga typer står i
     `references/placement.md`.
   - Vilka värden, och för vilken period: innevarande (`current`), jämförelse (`comparison`),
     förändring (`change`).
   - Summor för hela rapporten, en rad per avtal, eller en rad per kombination (block).
   - Språk. Använd `[trans.*]` för rubriker och etiketter om mallen ska fungera på flera språk, och
     utelämna då `language`. Finns ingen översättningsnyckel för en etikett: skriv fast text och säg
     det i överlämningen. Låna inte en nyckel som betyder något annat.
   - Diskonterat eller odiskonterat. Skulder finns ofta i två varianter (`debt_year_2` och
     `debt_year_2_discounted`). Den diskonterade är balansräkningens belopp, den odiskonterade är
     framtida betalningar. Fråga om det inte framgår.
2. **Slå upp koderna.** Hitta aldrig på en kod. Läs filen för rätt sektion i `references/codes/`.
   Varje fält står där med svensk och engelsk etikett och en ekonomisk förklaring. Sök på ett
   kärnord ur det användaren nämner, till exempel `grep -ri "långfristig" references/codes/`.
   Undvik siffror och streck i sökningen, de skrivs olika. Finns en etikett i `trans.md` men inget
   värdefält med samma namn, så finns värdet inte: räkna fram det med en formel.
3. **Utgå från en befintlig mall när det passar.** `references/global-templates.md` listar de globala
   mallarna och delarna, och `references/templates/` visar deras celler, format och stil.
4. **Skriv specen** som JSON. Formatet står i `references/excel-format.md`, ett komplett exempel finns
   i `examples/leasingskuld-per-kombination.json`.
5. **Bygg och validera:**
   ```
   python3 scripts/build_xlsx.py <spec.json> <ut.xlsx>
   ```
   Skriptet kräver bara Python 3. Finns inte kommandot `python3`, använd `python`. Skriv specen och
   Excel-filen i en arbetskatalog, inte i skillens katalog. Rätta alla `FEL`. Läs varje `VARNING` och rätta den, eller förklara
   för användaren varför den får stå kvar. Skriptet skriver ingen fil så länge det finns fel.
6. **Lämna över** Excel-filen som en fil användaren kan ladda ner, med en kort beskrivning på vanlig
   svenska: vilka flikar, vilka värden, var blocket ligger och vilka antaganden du gjorde. Användaren
   är oftast ekonom, inte utvecklare: förklara i redovisningstermer och visa inte JSON eller
   skriptutskrifter om ingen ber om det.

För att granska en mall någon annan har gjort: `python3 scripts/validate.py <spec.json | mall.xlsx>`.

## Koderna i korthet

En kod är `[` + en punktseparerad sökväg + `]`. Stora och små bokstäver spelar ingen roll. Skriv med
gemener, som de globala mallarna.

| Sort | Form | Exempel | Vad som händer |
|---|---|---|---|
| Grundkod | `[sektion.…​.fält]` | `[summary.current.interest]` | Byts mot ett värde. Flera koder och text kan stå i samma cell. |
| Arraykod | `[contracts.fält]` | `[contracts.name]` | En rad per avtal, nedåt från cellen. Inget index, ingen nivå. |
| Blockkod | `[block.sektion.…​.fält]` | `[block.consolidation.group.current.interest]` | Blockytan upprepas en gång per kombination i en generatorrapport. |
| Generatorkod | `[generator.<kod>.sektion.…​.fält]` | `[generator.A3K7TBILV1.summary.current.interest]` | Värdet för en bestämd kombination. |
| Översättning | `[trans.sektion.nyckel]` | `[trans.summary.interest]` | Texten på rapportens språk. |
| Döljmarkör | `[$=nyckel]` | `[$=report.currency]` | Tömmer hela cellen när nyckeln saknar värde. |

Sektioner och deras form:

| Sektion | Form | Innehåll | Fil |
|---|---|---|---|
| `report` | `[report.fält]`, `[report.filters.x]`, `[report.meta.<kundens nyckel>]` | Rapportens huvud: namn, bolag, period, valuta | `codes/report.md` |
| `summary` | `[summary.{comparison,change,current}.fält]` | Noter och summor för hela rapporten | `codes/summary.md` |
| `consolidation` | `[consolidation.{entity,group,adjustment}.{comparison,change,current}.fält]` | Resultat- och balansräkning enligt IFRS 16 | `codes/consolidation.md` |
| `booking` | `[booking.{debet,credit}.fält]` | Bokföringsorder IFRS 16 | `codes/booking.md` |
| `k3consolidation` | som `consolidation` | Local GAAP / K3 | `codes/k3consolidation.md` |
| `k3booking`, `k3` | `[k3booking.{debet,credit}.fält]` | Bokföringsorder Local GAAP | `codes/k3booking.md`, `codes/k3.md` |
| `conversion` | `[conversion.{entity,concern}.{current,comparison}.fält]` | Omräkningsdifferens | `codes/conversion.md` |
| `currency` | `[currency.fält]` | Valutakurser | `codes/currency.md` |
| `rkrr5` | som `consolidation` | RKR R5 | `codes/rkrr5.md` |
| `translation_reserve` | `[translation_reserve.{comparison,change,current}.fält]` | Omräkningsreserv | `codes/translation_reserve.md` |
| `contracts`, `contracts_ended` | `[contracts.fält]` | Aktiva och avslutade avtal, en rad per avtal | `codes/contracts.md`, `codes/contracts_ended.md` |
| `trans` | `[trans.sektion.nyckel]` | Alla översatta texter | `codes/trans.md` |

`entity` är juridisk person, `group` är koncern och `adjustment` är konsolideringsjusteringen mellan dem.
Rapportens rot heter `report` även om fliken kallas Intro, och Local GAAP heter `k3consolidation`.

Forecastmallar (`FORECAST`) har egna koder: `[periods.*]`, `[combinations.*]` och en kortare
`[contracts.*]`. Se `references/placement.md` och `references/templates/mall-forecastrapport-ny.md`.

## Placeringsregler

De här reglerna följer av hur Leasify tolkar mallen. Valideraren kontrollerar dem. Bakgrund och
detaljer står i `references/placement.md`, läs den innan du bygger något med block eller formler.

1. **En arraykod står ensam i sin cell.** Ingen text, formel eller annan kod bredvid. Lägg alla
   arraykoder på samma rad, med rubrikraden ovanför.
2. **Inget under en arraykod.** Den skriver en rad per avtal nedåt och skriver över det som står där.
   Antalet rader är okänt när mallen byggs. Lägg avtalslistan sist på fliken, helst på en egen flik.
3. **Ett block per flik, och inget under blocket.** Blocket skriver (antal kombinationer × blockets
   höjd) rader nedåt från sin översta rad och skriver över allt i vägen.
4. **Summor över ett block eller en avtalslista ligger ovanför**: rubriker på rad 1, summan på rad 2
   och koderna på rad 3, med `=SUM(E3:E5000)` som summa. Låt området gå långt ned, antalet rader är
   okänt.
5. **Blockkoder står bara i blockytan**, och blockytan anges uttryckligen (`"block": "A4:E4"`).
   Specialkoder i block: `[block.code]`, `[block.name]`, `[block.keys.1]` (räknas från 1).
6. **Formler i block är relativa, håller sig inom blocket och pekar på celler, inte på koder.** Alla
   radnummer i formeln förskjuts när blocket upprepas. Skriv aldrig `$` i en blockformel.
7. **Formler skrivs på engelska med kommatecken**: `=IF(SUM(B3:B7)<>0,SUM(B3:B7),"")`. Koder i
   formler måste ge tal: `=[summary.current.interest]-[summary.comparison.interest]`.
8. **Döljmarkören är `[$=nyckel]`**, i samma cell som det den ska dölja. Skriv aldrig `[!nyckel]`,
   den tömmer alltid cellen.
9. **Fliknamn är högst 30 tecken.** `[trans.summary.title]` som fliknamn översätts.
10. **Block- och generatorkoder ger bara värden i en generatorrapport** (`GENERATOR` eller `TOTAL`).
    Föredra block framför generatorkoder: kombinationernas koder är kundens egna.

Avtalens fält (`[contracts.*]`) har ingen periodnivå. Det finns ett värde per avtal och fält.

## Stil

Rapportdesignern lagrar utseende som CSS per cell, inte som Excel-stilar. Bara det som står i
`references/formatting.md` överlever vägen in i designern och ut i en exporterad rapport. Läs den
innan du gör något utöver det vanliga, och lova aldrig sammanfogade celler, villkorsformatering,
kursiv eller bilder: de stöds inte.

Följ de globala mallarna om användaren inte ber om något annat:

- Rubrikrad: 24 px, vit text på `#4E758D`, radhöjd 60.
- Underrubrik: 16 px med linje under.
- Etiketter i kolumn A (bredd 300–500 px), värden högerställda i kolumner om 155 px.
- Jämförelse, förändring, innevarande i den ordningen: `[report.period_start_previous]`,
  `[trans.summary.change]`, `[report.period_start]` som kolumnrubriker.
- Talformat `# ##0` på belopp. Typsnitt Arial 12 är standard och behöver inte anges.

## Underhåll

Katalogen i `references/` är genererad ur Leasify App och ska inte redigeras för hand. Verktygen
för att bygga om den finns i skillens git-repo, inte i den uppladdade zip-filen:

```
scripts/refresh_catalog.sh [~/dev/app]
```

Kör den när koder, språkfiler eller globala mallar har ändrats i appen, och granska diffen.
`references/catalog.json` anger datumet då katalogen byggdes. Källorna i appen:

- `app/Modules/Report/ReportDesignerParser.php`: hur koder, döljmarkörer och block tolkas.
- `app/Support/Reports/DtoSkeleton.php` och `app/Data/Ifrs/IfrsData/`: vilka koder som finns.
- `config/report_codes.php`, `lang/sv/report_codes.php`, `lang/sv/dto_helper.php`: kodformer och förklaringar.
- `app/Modules/Report/ReportDesignerPartExpander.php`: delade flikar (delar).

Nya regler läggs i `references/placement.md` (koder och block), `references/formatting.md`
(utseende) eller `references/excel-format.md` (filformatet), och som kontroller i `scripts/rdlib.py`.
