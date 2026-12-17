# `k3consolidation` – Local GAAP / K3 – konsolidering

Kodform: `[k3consolidation.<prefix>.<fält>]` där prefix är något av:

`entity.comparison`, `entity.change`, `entity.current`, `group.comparison`, `group.change`, `group.current`, `adjustment.comparison`, `adjustment.change`, `adjustment.current`

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `leasing_fees` | Leasingavgifter | Lease payments | ja | Resultaträkning: leasingavgifter. I K3 kostnadsförs operationell leasing löpande, medan finansiell leasing aktiveras och skrivs av. |
| `depreciation` | Avskrivningar | Depreciation | ja | Resultaträkning: avskrivningar på finansiellt leasade anläggningstillgångar. |
| `interest` | Betald ränta | Interest paid | ja | Resultaträkning: räntekostnad på leasingskulden (finansiell post). |
| `deferred_tax` | Uppskjuten skatt | Deferred tax | ja | Resultaträkning: periodens uppskjutna skatt enligt K3. |
| `other_operating_income` | Övrig rörelseintäkt | Other operating income | ja | Resultaträkning: övriga rörelseintäkter kopplade till leasing. |
| `result` | Resultat | Result | ja | Resultaträkning: periodens nettoresultat av K3-leasingredovisningen. |
| `access_rights` | Nyttjanderättstillgång | Right of Use Asset |  | Balansräkning, tillgångssidan: bokfört värde på de leasade anläggningstillgångarna. |
| `reclassification` | Omklassificering | Reclassification | ja | Balansräkning: omklassificeringar mellan poster. |
| `deferred_tax_assets` | Uppskjuten skattefordran | Deferred tax asset | ja | Balansräkning: uppskjuten skattefordran. |
| `first_increased_rents` | Första förhöjda hyror | Initial increased rents | ja | Balansräkning: kontantinsatser (första förhöjda hyror) som aktiverats. |
| `prepaid_leasing_fees` | Förutbetalda leasingavgifter | Prepaid lease payments | ja | Balansräkning: förutbetalda leasingavgifter. |
| `accrued_rents` | Upplupen hyra | Accrued rent | ja | Balansräkning: upplupen hyra (interimsskuld). |
| `cash` | Kassa | Cash | ja | Balansräkning: kassaeffekt av leasingbetalningarna. |
| `total_assets` | Summa tillgångar | Total Assets | ja | Balansräkning: summa tillgångar i K3-leasingredovisningen. |
| `balanced_result` | Balanserat resultat | Retained earnings | ja | Eget kapital: balanserat resultat från tidigare perioder. |
| `yearly_result` | Årets resultat | Profit for the year | ja | Eget kapital: årets resultat. |
| `translation_difference` | Omräkningsdifferens | Translation difference | ja | Eget kapital: omräkningsdifferens vid valutakonsolidering. |
| `divestment` | Avyttring * | Disposal * | ja | Avyttring av tillgångar/skulder under perioden. |
| `subsidiary_equity_transfer` | Intern EK-överföring | Internal equity transfer | ja | Eget kapital: intern EK-överföring vid dotterbolagsbyte, debet (−) i det gamla bolaget och kredit (+) i det nya. |
| `long_term_debt` | Långfristig skuld | Long-term debt | ja | Balansräkning: långfristig leasingskuld. |
| `short_term_debt` | Kortfristig skuld | Short-term debt | ja | Balansräkning: kortfristig leasingskuld. |
| `total_equity_and_liabilities` | Summa eget kapital och skulder | Total Equity and Liabilities | ja | Balansräkning: summa eget kapital och skulder. |
| `control_row` | Kontrollrad | Control row | ja | Kontrollrad för avstämning – ska vara noll när balansräkningen går ihop. |
| `exchange_difference_debt` | Valutakursdifferens leasingskuld | Exchange difference lease liability |  |  |
| `acquisition` | Anskaffningsvärde | Acquisition cost | ja | Balansräkning: anskaffningsvärde på den finansiellt leasade anläggningstillgången (K3-specifikt, motsvarar inte IFRS 16:s nyttjanderätt). |
| `ack_depreciation` | Ack. Avskrivning | Accumulated depreciation | ja | Balansräkning: ackumulerade avskrivningar på den leasade anläggningstillgången. Anskaffningsvärde minus detta ger bokfört värde (K3-specifikt). |
