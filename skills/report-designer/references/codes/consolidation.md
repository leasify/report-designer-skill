# `consolidation` – Konsolidering (IFRS 16)

Kodform: `[consolidation.<prefix>.<fält>]` där prefix är något av:

`entity.comparison`, `entity.change`, `entity.current`, `group.comparison`, `group.change`, `group.current`, `adjustment.comparison`, `adjustment.change`, `adjustment.current`

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `leasing_fees` | Leasingavgifter | Leasing Fees | ja | Resultaträkning: leasingavgifter (i den utsträckning de kostnadsförs separat). |
| `depreciation` | Avskrivningar | Depreciation | ja | Resultaträkning: avskrivningar på nyttjanderättstillgångarna. |
| `interest` | Betald ränta | Paid Interest | ja | Resultaträkning: räntekostnad på leasingskulderna (finansiell post). |
| `deferred_tax` | Uppskjuten skatt | Deferred Tax | ja | Resultaträkning: periodens uppskjutna skatt. |
| `other_operating_income` | Övrig rörelseintäkt | Other Operating Income | ja | Resultaträkning: övriga rörelseintäkter kopplade till leasing. |
| `result` | Resultat | Result | ja | Resultaträkning: periodens nettoresultat av leasingredovisningen (avskrivning och ränta jämfört med intäkter). |
| `access_rights` | Nyttjanderättstillgång | Right of Use Asset | ja | Balansräkning, tillgångssidan: nyttjanderättstillgångarnas bokförda värde. |
| `reclassification` | Omklassificering | Reclassification | ja | Balansräkning: omklassificeringar mellan poster. |
| `deferred_tax_assets` | Uppskjuten skattefordran | Deferred Tax Assets | ja | Balansräkning: uppskjuten skattefordran. |
| `first_increased_rents` | Första förhöjda hyror | First Increased Rents | ja | Balansräkning: kontantinsatser (första förhöjda hyror) som aktiverats. |
| `prepaid_leasing_fees` | Förutbetalda leasingavgifter | Prepaid Leasing Fees | ja | Balansräkning: förutbetalda leasingavgifter. |
| `accrued_rents` | Upplupen hyra | Accrued Rent | ja | Balansräkning: upplupen hyra (interimsskuld). |
| `cash` | Kassa | Cash | ja | Balansräkning: kassaeffekt av leasingbetalningarna. |
| `total_assets` | Summa tillgångar | Total Assets | ja | Balansräkning: summa tillgångar i leasingredovisningen. |
| `balanced_result` | Balanserat resultat | Balanced Result | ja | Eget kapital: balanserat resultat från tidigare perioder. |
| `yearly_result` | Årets resultat | Annual Result | ja | Eget kapital: årets resultat. |
| `translation_difference` | Omräkningsdifferens | Translation Difference | ja | Eget kapital: omräkningsdifferens vid valutakonsolidering. |
| `divestment` | Avyttring * | Divestment * | ja | Avyttring av tillgångar/skulder under perioden. |
| `subsidiary_equity_transfer` | Intern EK-överföring | Internal equity transfer | ja | Eget kapital: intern EK-överföring vid dotterbolagsbyte, debet (−) i det gamla bolaget och kredit (+) i det nya. |
| `long_term_debt` | Långfristig skuld | Long-Term Debt | ja | Balansräkning: långfristig leasingskuld. |
| `short_term_debt` | Kortfristig skuld | Short-Term Debt | ja | Balansräkning: kortfristig leasingskuld. |
| `total_equity_and_liabilities` | Summa eget kapital och skulder | Total Equity and Liabilities | ja | Balansräkning: summa eget kapital och skulder. |
| `control_row` | Kontrollrad | Control Row | ja | Kontrollrad för avstämning – summa tillgångar minus summa eget kapital och skulder. Ska vara noll när balansräkningen går ihop. |
| `exchange_difference_debt` | Valutakursdifferens leasingskuld | Exchange difference lease liability |  |  |
