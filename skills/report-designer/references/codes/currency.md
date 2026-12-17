# `currency` – Valutakurser

Kodform: `[currency.<fält>]`.

Listor (inte skalära värden, ger tom cell som vanlig kod): `contracts_without_rate`.

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `provider` | Källa för valutakurs | Exchange rate source | ja |  |
| `from_name` | Från valuta | From currency | ja |  |
| `to_name` | Till valuta | To currency | ja |  |
| `average_pre` | Fg. genomsnittskurs | Previous average exchange rate | ja |  |
| `balance_in_pre` | Fg. ing. balanskurs | Previous opening balance exchange rate | ja |  |
| `balance_out_pre` | Fg. utg. balanskurs | Previous closing balance exchange rate | ja |  |
| `average` | Genomsnittskurs | Average exchange rate | ja |  |
| `balance_in` | Ingående balanskurs | Opening balance exchange rate | ja |  |
| `balance_out` | Utgående balanskurs | Closing balance exchange rate | ja |  |
| `mode` | Valutaläge | Currency mode |  |  |
| `mode_label` | Valutaläge | Currency mode |  |  |
| `contracts_without_rate` | Avtal utan historisk kurs | Contracts without historical rate |  |  |
