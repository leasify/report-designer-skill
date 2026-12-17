# `conversion` – Omräkningsdifferens

Kodform: `[conversion.<prefix>.<fält>]` där prefix är något av:

`entity.current`, `entity.comparison`, `concern.current`, `concern.comparison`

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `balance_result` | Ingående balanserat resultat | Opening Balance Result | ja | Ingående balanserat resultat som ligger till grund för omräkningsdifferensen. |
| `year_result` | Periodens resultat | Period Result | ja | Periodens resultat som ligger till grund för omräkningsdifferensen. |
| `translation_difference` | Omräkningsdifferens | Translation Difference | ja | Beräknad omräkningsdifferens som uppstår eftersom ingående balans räknas om med ingående kurs, periodens resultat med genomsnittskurs och utgående balans med balansdagens kurs. Redovisas i eget kapital. |
