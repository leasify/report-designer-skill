# `report` – Intro – rapportens huvud

Kodform: `[report.<fält>]`, eller `[report.<prefix>.<fält>]` för fälten som ligger under:

`filters`

Kundspecifika nycklar (finns bara i en riktig rapport): `[report.meta.<nyckel>]`.

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `date` | Rapport uttagen | Report generated | ja | Datum då rapporten togs ut. Avgör vilka data och kurser som låg till grund för beräkningen. |
| `name` |  |  | ja |  |
| `type` |  |  |  |  |
| `company` |  |  | ja |  |
| `template` | Rapportmall | Report template | ja | Den rapportmall som användes vid genereringen och som styr vilka rader och konton som visas. |
| `currency` | Valuta | Currency | ja | De valutakurser och den valutakod som använts i rapporten. |
| `cost_places` | Kostnadsställen | Cost centres |  | Kostnadsställen som mallen filtrerar avtalen på. Finns bara under: filters. |
| `units` | Enheter | Units |  | Enheter som mallen filtrerar avtalen på. Finns bara under: filters. |
| `categories` | Kategorier | Categories |  | Kategorier som mallen filtrerar avtalen på. Finns bara under: filters. |
| `contract_types` | Avtalstyper | Contract types |  | Avtalstyper som mallen filtrerar avtalen på. Finns bara under: filters. |
| `dimension1` | Dimension 1 | Dimension 1 |  | Värden i dimension 1 som mallen filtrerar avtalen på. Finns bara under: filters. |
| `dimension2` | Dimension 2 | Dimension 2 |  | Värden i dimension 2 som mallen filtrerar avtalen på. Finns bara under: filters. |
| `dimension3` | Dimension 3 | Dimension 3 |  | Värden i dimension 3 som mallen filtrerar avtalen på. Finns bara under: filters. |
| `dimension4` | Dimension 4 | Dimension 4 |  | Värden i dimension 4 som mallen filtrerar avtalen på. Finns bara under: filters. |
| `dimension5` | Dimension 5 | Dimension 5 |  | Värden i dimension 5 som mallen filtrerar avtalen på. Finns bara under: filters. |
| `period_start` | Periodslut | Period end | ja | Periodens slutdatum, dvs. balansdagen som alla utgående balanser och löptidsanalyser utgår från. |
| `period_start_previous` | Periodstart | Period start | ja | Startpunkten för föregående period, som används för att ta fram jämförelsetal och ingående balanser. |
| `period_start_friendly` | Startdatum | Start date | ja |  |
| `user` | Användare | User | ja | Användaren som genererade rapporten. |
| `count` | Antal | Count |  | Antal avtal som ingår i rapporten. |
| `counter` | Räknare | Counter |  |  |
| `tax_month` |  |  |  |  |
| `close_date` |  |  |  |  |
| `close_date_friendly` |  |  |  |  |
| `currency_convert` |  |  |  |  |
