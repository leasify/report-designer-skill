# Formateringskontraktet

Hur utseende översätts mellan rapportdesignern och Excel. Tre delar ska följa samma regler:

- **Skillen**, som skriver Excel-filer (`scripts/rdlib.py`).
- **Importen** i Leasify App, som läser dem.
- **Exporten** i Leasify App (`ReportDesignerExport`), som skriver Excel ur en mall eller rapport.

Principen: **exporten bestämmer, importen är dess exakta spegelbild.** En mall som exporteras och
importeras igen ska komma tillbaka oförändrad. Skillen skriver filer som ser ut som exportens.

Kontraktet är version 1 och ett förslag. Avsnittet [Luckor i exporten i dag](#luckor-i-exporten-i-dag)
visar var appen ännu inte följer det.

## Innehåll

- [Två modeller](#två-modeller)
- [Den normaliserade formen](#den-normaliserade-formen)
- [Översättningen](#översättningen)
- [Mått](#mått)
- [Talformat](#talformat)
- [Normalisering vid import](#normalisering-vid-import)
- [Det som inte stöds](#det-som-inte-stöds)
- [Luckor i exporten i dag](#luckor-i-exporten-i-dag)
- [Rundresetestet](#rundresetestet)
- [För skillen](#för-skillen)

## Två modeller

Rapportdesignern bygger på jspreadsheet och lagrar utseendet på fyra ställen per flik:

| Fält | Innehåll | Exempel |
|---|---|---|
| `style` | En CSS-sträng per cell | `"A1": "font-size:24px;background-color:#4E758D;color:#ffffff"` |
| `cells` | Appens egna nycklar per cell | `"B4": {"customFormat": "# ##0", "customType": "number"}` |
| `columns` | Bredd per kolumn, i pixlar | `{"width": 155, "type": "text"}` |
| `rows` | Höjd per rad, i pixlar | `{"height": 60}` |

Excel har i stället namngivna stilar med typsnitt, fyllning, kantlinjer, justering och talformat, och
mäter i punkter och teckenbredder. Ingenting översätts av sig självt.

## Den normaliserade formen

Mallar i databasen innehåller många varianter, bland annat sådant som klistrats in från Excel. För att
exporten ska kunna vara enkel finns en snäv form som allt nytt ska hålla sig till. Importen skriver
alltid den här formen, och skillen använder bara den.

| Egenskap | Tillåtna värden | Standard (skrivs inte ut) |
|---|---|---|
| `font-family` | Ett typsnittsnamn | `Arial` |
| `font-size` | `Npx`, heltal | `12px` |
| `font-weight` | `bold` | normal |
| `color` | `#RRGGBB` | svart |
| `background-color` | `#RRGGBB` | ingen fyllning |
| `text-align` | `left`, `center`, `right` | `left` |
| `vertical-align` | `top`, `middle`, `bottom` | `middle` |
| `border-top`, `border-bottom`, `border-left`, `border-right` | `1px <solid\|dashed\|dotted\|double> #RRGGBB` | ingen linje |

Egenskaperna skrivs i den här ordningen, åtskilda med `;` och utan mellanslag, så att två mallar med
samma utseende får samma sträng. Standardvärden utelämnas.

## Översättningen

| I designern | I Excel | Anmärkning |
|---|---|---|
| `font-family: X` | Typsnittets namn | |
| `font-size: Npx` | Storlek N punkter | Talet skrivs rakt av: 24 px är 24 punkter. |
| `font-weight: bold` | Fet | |
| `color: #RRGGBB` | Textfärg | |
| `background-color: #RRGGBB` | Hel fyllning | Mönster och toningar stöds inte. |
| `text-align` | Vågrät justering | `left`, `center`, `right` |
| `vertical-align` | Lodrät justering | `middle` är `center` i Excel |
| `border-<sida>: 1px solid #RRGGBB` | Tunn linje | |
| `border-<sida>: 1px dashed/dotted/double #RRGGBB` | Streckad, prickad, dubbel | Linjens tjocklek bevaras inte. |
| `customFormat` | Talformat | Se [Talformat](#talformat). |
| `customType: number` | Cellen har ett talformat | Härleds vid import. |
| `columns[i].width` | Kolumnbredd | Se [Mått](#mått). |
| `rows[i].height` | Radhöjd | Se [Mått](#mått). |

## Mått

Designern mäter i pixlar. Omräkningen är den som exporten gör i dag, med arbetsbokens standardtypsnitt
satt till Arial 12:

| Mått | Till Excel | Från Excel | Standard |
|---|---|---|---|
| Textstorlek | N px blir N punkter | N punkter blir N px | 12 |
| Radhöjd | N px blir N punkter | N punkter blir N px | 26 |
| Kolumnbredd | bredd = px × 9,140625 / 64, fyra decimaler | px = bredd × 64 / 9,140625, avrundat till heltal | 100 |

Kolumnbredden är PhpSpreadsheets egen omräkning för Arial 12: `setWidth($px, 'px')` vid export och
`getWidth('px')` vid import. Den stämmer bara när standardtypsnittet är Arial 12, så både exporten och
skillen sätter det. Importen ska räkna med Arial 12 även om filen anger något annat.

Kontrollerat mot PhpSpreadsheet i appen: 100, 155, 360 och 514 px kommer tillbaka som exakt samma tal.

Radhöjd och textstorlek räknas inte om. 26 i designern blir 26 punkter i Excel, vilket är cirka 35
pixlar på skärmen. Raderna är alltså något högre i Excel än i designern. Det är ett medvetet val att
behålla, eftersom alla befintliga rapporter redan ser ut så.

## Talformat

| I designern (`customFormat`) | I Excel | Betydelse |
|---|---|---|
| `0` | `0` | Heltal |
| `0.00` | `0.00` | Två decimaler |
| `# ##0` | `#,##0` | Tusentalsavgränsare |
| `# ##0.00` | `#,##0.00` | Tusentalsavgränsare, två decimaler |
| `#,##0` | `#,##0` | Samma som `# ##0` |
| `#,##0.00` | `#,##0.00` | Samma som `# ##0.00` |
| Annat | Oförändrat | Till exempel `0.0%` eller `yyyy-mm-dd` |

I Excel är ett mellanslag i ett talformat ett vanligt tecken, inte en tusentalsavgränsare. `# ##0`
visar 1234567 som `1234 567`. Avgränsaren skrivs `,` i formatet och visas enligt användarens
språkinställning, alltså som mellanslag i en svensk Excel. Därför skrivs `# ##` om till `#,##` på väg
ut, på samma sätt som `toExcelFormat` i appens renderingsplugin gör.

Det gör att två format i designern blir samma i Excel. På väg in väljs husets form: `#,##0` blir
`# ##0` och `#,##0.00` blir `# ##0.00`.

`customType` sätts till `number` när cellen har ett talformat och inte annars. Celltypen `image`
stöds inte i filen.

## Normalisering vid import

Importen tar emot vad som helst som Excel kan spara och skriver den normaliserade formen:

| In | Ut |
|---|---|
| Temafärger och indexerade färger | `#RRGGBB`, uträknad |
| Färg med genomskinlighet | `#RRGGBB`, genomskinligheten släpps |
| Storlek med decimaler, `10.5` | Närmaste heltal |
| Tjock eller medeltjock linje | `1px solid` |
| Alla streckade varianter | `1px dashed` |
| Justering `general`, `justify`, `fill` | Utelämnas, standard gäller |
| Lodrät justering `center` | `middle` |
| Typsnitt som är arbetsbokens standard | Utelämnas |
| Värden som är standard | Utelämnas |
| Kolumn utan egen bredd | 100 |
| Rad utan egen höjd | 26 |

Samma normalisering bör köras en gång över befintliga mallar, så att exporten slipper känna till de
gamla varianterna. Se nästa avsnitt.

## Det som inte stöds

Importen varnar och släpper det här, i stället för att avvisa filen. Användaren ska se en lista över
vad som inte följde med.

- Sammanfogade celler. Innehållet behålls i den översta vänstra cellen.
- Villkorsformatering.
- Kursiv, understrykning och genomstrykning.
- Radbrytning i cell, indrag och roterad text.
- Mönsterfyllning och toningar.
- Bilder, diagram, kommentarer och dataverifiering.
- Dolda rader och kolumner, grupperingar och låsta rutor.
- Olika formatering inom samma cell.

Kursiv finns i två celler i dagens mallar och är en rimlig första utökning. Den kräver en ny rad i
tabellerna ovan och stöd i exporten.

## Luckor i exporten i dag

`ReportDesignerExport::setStyles` förstår bara en del av det som står i mallarna. Räknat över samtliga
mallar i en lokal databas:

| I mallarna | Antal celler | Vad exporten gör | Åtgärd |
|---|---|---|---|
| `border: 1px solid #hex` (kortform) | 272 | Ignorerar linjen | Normalisera till fyra sidor |
| `background-color: #abc` (tre tecken) | 168 | Skickar en ogiltig färg | Normalisera till sex tecken |
| `font-size: large`, `x-large` | 50 | Storlek 0 | Normalisera till `18px` och `24px` |
| `font-family: default` | 104 | Typsnitt med namnet "default" | Utelämna |
| `font-style: italic` | 2 | Ignoreras | Släpp, eller lägg till stöd |
| `text-align: general` | 15 | Skrivs som den är | Utelämna |
| `# ##0` som talformat | 264 000 | Skrivs oförändrat | Skriv `#,##0`, se [Talformat](#talformat) |
| Kolumn med bredd 100 | | Hoppas över, får Excels standardbredd | Skriv alltid bredden |

Den näst sista raden märks i stora tal: `1234567` visas i dag som `1234 567` i den exporterade filen.

Renderingspluginet i JavaScript (`report-designer-render-plugin.js`) har egna faktorer: textstorlek
× 1,3, kolumnbredd × 1,19 och radhöjd × 4/3. Det är en andra omräkning vid sidan av PHP-exporten.
En av dem bör vara den enda. Kontraktet utgår från PHP-exporten, eftersom den används när en rapport
laddas ner.

## Rundresetestet

Beviset för att kontraktet håller är ett test i appen:

1. Ta en mall i normaliserad form.
2. Exportera den till Excel.
3. Importera filen.
4. Kräv att `style`, `cells`, `columns` och `rows` är identiska med utgångsläget.

Testet ska köras på de globala mallarna och på en mall som använder varje rad i tabellerna ovan. Ett
andra test tar en fil byggd av skillen (`examples/leasingskuld-per-kombination.json`) och kontrollerar
att importen ger de värden specen anger.

## För skillen

Skillen håller sig till en liten del av kontraktet, så att mallarna ser ut som Leasifys egna:

| I specen | Blir i designern |
|---|---|
| `"size": 24` | `font-size:24px` |
| `"bold": true` | `font-weight:bold` |
| `"color": "#ffffff"` | `color:#ffffff` |
| `"background": "#4E758D"` | `background-color:#4E758D` |
| `"align": "right"` | `text-align:right` |
| `"valign": "top"` | `vertical-align:top` |
| `"border_bottom": "#000000"` eller `true` | `border-bottom:1px solid #000000` |
| `"format": "# ##0"` | `customFormat: "# ##0"`, `customType: "number"` |
| `"columns": {"A": 300}` | `columns[0].width = 300` |
| `"rows": {"1": 60}` | `rows[0].height = 60` |

Storlekarna i redigerarens verktygsfält är 10, 12, 14, 16, 18 och 24. Använd dem.

Paletten i de globala mallarna:

| Användning | Värde |
|---|---|
| Rubrikrad, bakgrund | `#4E758D` |
| Rubrikrad, text | `#ffffff` |
| Linjer | `#000000` |
| Rubrikrad | 24 px, radhöjd 60 |
| Underrubrik | 16 px med linje under |
| Brödtext | 12 px (standard), radhöjd 26–28 |

Hitta inte på egna färger. Vill användaren ha en annan färgsättning: fråga efter färgkoderna.
