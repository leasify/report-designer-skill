# Globala mallar och delar

Genererad ur den lokala databasen av `scripts/refresh_catalog.sh`. Visar de aktiva globala mallarna
och Leasifys delade flikar (delar). Använd dem som förebild för uppställning, koder och stil.

En flik som är kopplad till en del hämtar sitt innehåll från delen när mallen öppnas och när
rapporten genereras. Cellinnehållet står då i delens fil.

## Delar

| Del | Fliknamn | Rader | Block | Fil |
|---|---|---|---|---|
| Intro | `[trans.intro.title]` | 27 |  | [templates/del-intro.md](templates/del-intro.md) |
| Sammanfattning | `[trans.summary.title]` | 136 |  | [templates/del-sammanfattning.md](templates/del-sammanfattning.md) |
| Konsolidering | `[trans.consolidation.title]` | 121 |  | [templates/del-konsolidering.md](templates/del-konsolidering.md) |
| K3 | `[trans.local_gaap.title]` | 125 |  | [templates/del-k3.md](templates/del-k3.md) |
| Avtal | `[trans.contracts.title]` | 8 |  | [templates/del-avtal.md](templates/del-avtal.md) |
| Avslutade tillgångar | `[trans.contracts_ended.title]` | 8 |  | [templates/del-avslutade-tillgangar.md](templates/del-avslutade-tillgangar.md) |
| Sammanfattning – valuta | `[trans.summary.title]` | 144 |  | [templates/del-sammanfattning-valuta.md](templates/del-sammanfattning-valuta.md) |
| Omräkningsdifferens | `[trans.conversion.title]` | 11 |  | [templates/del-omrakningsdifferens.md](templates/del-omrakningsdifferens.md) |
| Valutakurser | `[trans.currency.title]` | 8 | A3:J3 | [templates/del-valutakurser.md](templates/del-valutakurser.md) |

## Mallar

### Forecastrapport NY (`FORECAST`)

global, standard för typen, id 218

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.sheets.index]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |
| 2 | `[trans.consolidation.title]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) | ifrs |
| 3 | `[trans.local_gaap.title]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |
| 4 | `[trans.sheets.total]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |
| 5 | `[trans.sheets.split]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |
| 6 | `[trans.sheets.contracts]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |
| 7 | `[trans.sheets.contracts_ended]` | egen flik, se [templates/mall-forecastrapport-ny.md](templates/mall-forecastrapport-ny.md) |  |

### Standardrapport v2 (`STANDARD`)

global, standard för typen, id 306

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning](templates/del-sammanfattning.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) | ifrs |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |

### Valutarapport v2 (`CURRENCY`)

global, standard för typen, id 307

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning – valuta](templates/del-sammanfattning-valuta.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) |  |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |
| 7 | `[trans.conversion.title]` | del [Omräkningsdifferens](templates/del-omrakningsdifferens.md) |  |

### Sammanslagen rapport v2 (`MERGE`)

global, standard för typen, id 308

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning](templates/del-sammanfattning.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) |  |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |

### Balansrapport v2 (`BALANCE`)

global, standard för typen, id 309

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning](templates/del-sammanfattning.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) |  |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |

### Totalrapport generator v2 (`TOTAL`)

global, standard för typen, id 310

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning – valuta](templates/del-sammanfattning-valuta.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) |  |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |
| 7 | `[trans.currency.title]` | del [Valutakurser](templates/del-valutakurser.md) | currency_convert |

### Rapportgenerator v2 (`GENERATOR`)

global, standard för typen, id 311

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | del [Sammanfattning – valuta](templates/del-sammanfattning-valuta.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) |  |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | del [Avtal](templates/del-avtal.md) |  |
| 6 | `[trans.contracts_ended.title]` | del [Avslutade tillgångar](templates/del-avslutade-tillgangar.md) |  |
| 7 | `[trans.currency.title]` | del [Valutakurser](templates/del-valutakurser.md) | currency_convert |

### RKR R5 rapport v2 (`RKRR5`)

global, standard för typen, id 312

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |
| 3 | `RKR R5 - Resultat- och Balansr` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |
| 4 | `NOT - Leasing` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |
| 5 | `[trans.contracts.title]` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |
| 6 | `[trans.contracts_ended.title]` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |
| 7 | `Input till not` | egen flik, se [templates/mall-rkr-r5-rapport-v2.md](templates/mall-rkr-r5-rapport-v2.md) |  |

### FRS 102 v2 (`STANDARD`)

global, id 313

| # | Fliknamn | Källa | Villkor |
|---|---|---|---|
| 1 | `[trans.intro.title]` | del [Intro](templates/del-intro.md) |  |
| 2 | `[trans.summary.title]` | egen flik, se [templates/mall-frs-102-v2.md](templates/mall-frs-102-v2.md) |  |
| 3 | `[trans.consolidation.title]` | del [Konsolidering](templates/del-konsolidering.md) | ifrs |
| 4 | `[trans.local_gaap.title]` | del [K3](templates/del-k3.md) |  |
| 5 | `[trans.contracts.title]` | egen flik, samma innehåll som i [RKR R5 rapport v2](templates/mall-rkr-r5-rapport-v2.md) |  |
| 6 | `[trans.contracts_ended.title]` | egen flik, samma innehåll som i [RKR R5 rapport v2](templates/mall-rkr-r5-rapport-v2.md) |  |

## Koder i mallarna som saknas i appens data

De här koderna står i en global mall men finns varken i rapportens data eller i språkfilerna.
De ger inget värde. Kopiera dem inte till nya mallar.

- `[contracts.incoming_deferred_tax]`
- `[contracts_ended.incoming_deferred_tax]`
- `[trans.meta.code]`
