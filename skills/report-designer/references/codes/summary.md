# `summary` – Sammanfattning – noter och summor

Kodform: `[summary.<prefix>.<fält>]` där prefix är något av:

`comparison`, `change`, `current`

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `leasing_fee` | Leasingavgifter | Lease Fees |  | Summa leasingavgifter för perioden, underlag till kassaflödet och leasingnoten. (Källfältet är märkt som oklart i koden och bör verifieras av ekonom.) |
| `interest` | Betald ränta | Paid Interest | ja | Summa betald ränta på leasingskulderna under perioden, en finansiell kostnad i resultaträkningen och en post i kassaflödet. |
| `amortisation` | Amortering | Amortization | ja | Summa amortering av leasingskulderna under perioden, dvs. den del av betalningarna som minskar skulden i balansräkningen. |
| `prepaid_leasing_fees` | Förbetalda leasinghyror | Prepaid Lease Rentals | ja | Förbetalda leasinghyror, en post i kassaflödet för betalt men ännu inte kostnadsfört. |
| `accrued_rents` | Upplupen hyra | Accrued Rent | ja | Upplupen hyra för perioden, dvs. kostnad som hör till perioden men ännu inte betalats. |
| `leasing_fees` | Under året kostnadsförda leasingavgifter | Lease Fees Expensed During the Year | ja | Under året kostnadsförda leasingavgifter, dvs. den leasingkostnad som belastat resultaträkningen. |
| `cash_flow` | Betalda ej kostnadsförda leasingavgifter | Paid but Not Expensed Lease Fees | ja | Betalda men ännu ej kostnadsförda leasingavgifter – avstämningspost mellan betalningar och resultatförd kostnad i kassaflödet. |
| `cash_flow_not_paid` | Tidigare förbetalda avgifter (del av kvartalshyror) | Previously Prepaid Fees (part of Quarterly Rentals) | ja | Tidigare förbetalda avgifter som ingår i periodens kvartalshyror, justering i kassaflödet. |
| `cash_flow_correction` | Korrigering tidigare förbetalda avgifter | Correction of Previously Prepaid Fees | ja | Korrigering av förbetalda avgifter på avtal som avslutats i förtid. |
| `cash_flow_correction_rate_effect` |  |  |  | Kurseffekt i korrigeringsraden: den del av raderna som löser upp ingående förskott räknas till ingående kurs i stället för utgående. Ingår i korrigeringen. |
| `debt_short_term` | Betalning inom 1 år | Payment within 1 Year | ja | Summa leasingbetalningar som förfaller inom 1 år (kortfristig del i löptidsnoten). |
| `debt_year_2` | Betalning 1-2 år | Payment 1-2 Years | ja | Summa leasingbetalningar som förfaller 1-2 år efter balansdagen. |
| `debt_year_3` | Betalning 2-3 år | Payment 2-3 Years | ja | Summa leasingbetalningar som förfaller 2-3 år efter balansdagen. |
| `debt_year_4` | Betalning 3-4 år | Payment 3-4 Years | ja | Summa leasingbetalningar som förfaller 3-4 år efter balansdagen. |
| `debt_year_5` | Betalning 4-5 år | Payment 4-5 Years | ja | Summa leasingbetalningar som förfaller 4-5 år efter balansdagen. |
| `debt_remaining_60` | Betalning efter 5 år | Payment after 5 Years | ja | Summa leasingbetalningar som förfaller efter 5 år. |
| `deferred_tax` | Uppskjuten skatt | Deferred tax | ja | Summa uppskjuten skatt i rapporten, från de temporära skillnaderna mellan tillgångar och skulder (skattenot). |
| `deferred_tax_reconciliation` | Varav skattejustering mot nettoskillnad RoU/skuld | Of which tax adjustment to net difference RoU/liability | ja | Del av årets uppskjutna skatt som justerar skattefordran till skatt på nyttjanderättstillgång minus skatt på leasingskuld, t.ex. differenser från tidigare år eller avslutade avtal. |
| `deferred_tax_asset` | Uppskjuten skattefordran avseende | Deferred tax asset regarding | ja | Uppskjuten skattefordran som uppstår när skulden överstiger tillgången. |
| `deferred_tax_access_assets` | Uppskjuten skatt på nyttjanderättstillgång | Deferred tax on right-of-use asset | ja | Uppskjuten skatt hänförlig till nyttjanderättstillgångarna. |
| `deferred_tax_current_liabilities` | Uppskjuten skatt på leasingskuld | Deferred tax on lease liability | ja | Uppskjuten skatt hänförlig till leasingskulderna. |
| `material_opening_accumulated_aquisition` | Ingående ackumulerade anskaffningsvärden | Opening Accumulated Acquisition Values | ja | Materiella anläggningstillgångar (nyttjanderätter): ingående ackumulerat anskaffningsvärde – startvärdet i anläggningsnoten. |
| `material_revalue` | Omvärdering | Revaluation | ja | Materiella anläggningstillgångar: omvärdering under perioden, t.ex. indexjusteringar och omförhandlingar. |
| `material_aquisition` | Inköp | Purchases | ja | Materiella anläggningstillgångar: periodens inköp/tillkommande anskaffningsvärden (nya avtal). |
| `material_disposals` | Utrangeringar anskaffningsvärde | Disposals of Acquisition Values | ja | Materiella anläggningstillgångar: periodens utrangeringar av anskaffningsvärde (avslutade avtal). |
| `debt_disposals` | Utrangeringar anskaffningsvärde | Disposals acquisition value | ja | Utrangeringar redovisade på skuldsidan (samma belopp som materiella utrangeringar, för avstämning mellan tillgång och skuld). |
| `debt_disposals_without_residual` | Utrangeringar ack. avskrivningar | Disposals Acc. Depreciation | ja | Utrangeringar av ackumulerade avskrivningar redovisade på skuldsidan (omvänt tecken). |
| `material_closing_accumulated_aquisition` | Utgående ackumulerade anskaffningsvärden | Closing Accumulated Acquisition Values | ja | Materiella anläggningstillgångar: utgående ackumulerat anskaffningsvärde på balansdagen. |
| `material_opening_accumulated_depreciation` | Ingående ackumulerade avskrivningar | Opening Accumulated Depreciation | ja | Materiella anläggningstillgångar: ingående ackumulerade avskrivningar. |
| `material_disposals_without_residual` | Utrangeringar ack. avskrivningar | Disposals Acc. Depreciation | ja | Materiella anläggningstillgångar: utrangeringar av ackumulerade avskrivningar. |
| `material_depreciation` | Avskrivningar | Depreciation | ja | Materiella anläggningstillgångar: periodens avskrivningar, en kostnad i resultaträkningen. |
| `material_closing_accumulated_depreciation` | Utgående ackumulerade avskrivningar | Closing Accumulated Depreciation | ja | Materiella anläggningstillgångar: utgående ackumulerade avskrivningar på balansdagen. |
| `material_reclassification` | Omklassificering | Reclassification | ja | Materiella anläggningstillgångar: omklassificeringar under perioden. |
| `material_closing_book_value` | Utgående bokfört värde anläggningstillgångar | Closing Book Value of Property, Plant and Equipment | ja | Materiella anläggningstillgångar: utgående bokfört värde (anskaffningsvärde minus ackumulerade avskrivningar). |
| `financial_opening_accumulated_aquisition` | Ingående ackumulerade anskaffningsvärden | Opening Accumulated Acquisition Values | ja | Kontantinsatser (del av anläggningstillgångar): ingående ackumulerat anskaffningsvärde. |
| `financial_aquisition` | Inköp | Purchases | ja | Kontantinsatser: periodens inköp/tillkommande. |
| `financial_disposals` | Utrangeringar kontantinsatser | Disposals of Cash Down Payments | ja | Kontantinsatser: periodens utrangeringar. |
| `financial_disposals_ffh` | Utrangeringar kontantinsatser | Disposals of Cash Down Payments | ja | Kontantinsatser (första förhöjd hyra): utrangeringar. |
| `financial_closing_accumulated_aquisition` | Utgående ackumulerade anskaffningsvärden | Closing Accumulated Acquisition Values | ja | Kontantinsatser: utgående ackumulerat anskaffningsvärde. |
| `financial_opening_accumulated_depreciation` | Ingående ackumulerade avskrivningar | Opening accumulated depreciation | ja | Kontantinsatser: ingående ackumulerade avskrivningar. |
| `financial_depreciation` | Avskrivningar | Depreciation | ja | Kontantinsatser: periodens avskrivningar. |
| `financial_disposals_without_residual` | Utrangeringar ack. avskrivningar kontantinsatser | Disposals accumulated depreciation cash contributions | ja | Kontantinsatser: utrangeringar av ackumulerade avskrivningar. |
| `financial_closing_accumulated_depreciation` | Utgående ackumulerade avskrivningar | Closing accumulated depreciation | ja | Kontantinsatser: utgående ackumulerade avskrivningar. |
| `financial_closing_book_value` | Utgående bokfört värde kontantinsatser (del av anläggningstillgångar) | Closing book value cash contributions (part of fixed assets) | ja | Kontantinsatser: utgående bokfört värde. |
| `material_cash_contribution_reclassification` | Omklassificering kontantinsats | Reclassification of down payment | ja | Materiella anläggningstillgångar: anskaffningsvärde som flyttats till kontantinsatsen när kontantinsatsen lagts in i efterhand på ett prisat avtal (negativt). |
| `material_cash_contribution_reclassification_depreciation` | Omklassificering kontantinsats, avskrivning | Reclassification of down payment, depreciation | ja | Materiella anläggningstillgångar: ackumulerad avskrivning som följt med till kontantinsatsen vid omklassificeringen (negativt). |
| `financial_cash_contribution_reclassification` | Omklassificering kontantinsats | Reclassification of down payment | ja | Kontantinsatser: anskaffningsvärde som flyttats hit från anläggningstillgången när kontantinsatsen lagts in i efterhand på ett prisat avtal. |
| `financial_cash_contribution_reclassification_depreciation` | Omklassificering kontantinsats, avskrivning | Reclassification of down payment, depreciation | ja | Kontantinsatser: ackumulerad avskrivning som följt med från anläggningstillgången vid omklassificeringen. |
| `financial_cash_contribution_addition` | Kontantinsats justerad i efterhand | Down payment adjusted afterwards | ja | Kontantinsatser: kontantinsats som lagts till i efterhand på ett avtal med diskonterat pris. Visas separat från periodens inköp. |
| `debt_year_2_discounted` | Förfaller senare än ett år men inom två år efter balansdagen | Due later than one year but within two years after the balance sheet date | ja | Skuld som förfaller 1-2 år efter balansdagen, till nuvärde (diskonterat). |
| `debt_year_3_discounted` | Förfaller senare än två år men inom tre år efter balansdagen | Due later than two years but within three years after the balance sheet date | ja | Skuld som förfaller 2-3 år efter balansdagen, till nuvärde (diskonterat). |
| `debt_year_4_discounted` | Förfaller senare än tre år men inom fyra år efter balansdagen | Due later than three years but within four years after the balance sheet date | ja | Skuld som förfaller 3-4 år efter balansdagen, till nuvärde (diskonterat). |
| `debt_year_5_discounted` | Förfaller senare än fyra år men inom fem år efter balansdagen | Due later than four years but within five years after the balance sheet date | ja | Skuld som förfaller 4-5 år efter balansdagen, till nuvärde (diskonterat). |
| `debt_remaining_60_discounted` | Förfaller senare än fem år efter balansdagen | Due later than five years after the balance sheet date | ja | Skuld som förfaller efter 5 år, till nuvärde (diskonterat). |
| `debt_short_term_discounted` | Kortfristiga skulder | Short-term liabilities | ja | Kortfristiga leasingskulder till nuvärde (diskonterat). |
| `debt_deduction_year_2` | Avdrag för betalda leasingavgifter senare än ett år men inom två år efter balansdagen | Deduction for paid lease payments later than one year but within two years after the balance sheet date | ja | Avdrag för betalda leasingavgifter, 1-2 år efter balansdagen (för att gå från nominella betalningar till nuvärde i noten). |
| `debt_deduction_year_3` | Avdrag för betalda leasingavgifter senare än två år men inom tre år efter balansdagen | Deduction for paid lease payments later than two years but within three years after the balance sheet date | ja | Avdrag för betalda leasingavgifter, 2-3 år efter balansdagen. |
| `debt_deduction_year_4` | Avdrag för betalda leasingavgifter senare än tre år men inom fyra år efter balansdagen | Deduction for paid lease payments later than three years but within four years after the balance sheet date | ja | Avdrag för betalda leasingavgifter, 3-4 år efter balansdagen. |
| `debt_deduction_year_5` | Avdrag för betalda leasingavgifter senare än fyra år men inom fem år efter balansdagen | Deduction for paid lease payments later than four years but within five years after the balance sheet date | ja | Avdrag för betalda leasingavgifter, 4-5 år efter balansdagen. |
| `debt_deduction_remaining_60` | Avdrag för betalda leasingavgifter senare än fem år efter balansdagen | Deduction for paid lease payments later than five years after the balance sheet date | ja | Avdrag för betalda leasingavgifter, efter 5 år. |
| `debt_deduction_sum` | Summa långfristiga skulder efter avdrag för betalda leasingavgifter | Total long-term liabilities after deduction for paid lease payments | ja | Summa långfristiga skulder efter avdrag för betalda leasingavgifter. |
| `cash_flow_deduction` | Avdrag för betalda leasingavgifter | Deduction for paid lease payments | ja | Avdrag för betalda leasingavgifter i kassaflödet. |
| `debt_deduction_leasing_fee_sum` | Summa kortfristiga skulder efter avdrag för betalda leasingavgifter | Total short-term liabilities after deduction for paid lease payments | ja | Summa kortfristiga skulder efter avdrag för betalda leasingavgifter. |
| `debt_incoming` | Ingående skulder inkl. förskottsbetalning | Incoming liabilities incl. advance payments | ja | Ingående leasingskulder vid periodens början (inkl. förskottsbetalning). |
| `debt_outgoing` | Utgående skulder | Outgoing liabilities | ja | Utgående leasingskulder på balansdagen. |
| `debt_outgoing_deduction` | Utgående skulder efter avdrag för betalda leasingavgifter | Outgoing liabilities after deduction for paid lease payments | ja | Utgående skulder efter avdrag för betalda leasingavgifter. |
| `debt_assets_diff` | Differens avskrivningar vs amorteringar | Difference depreciation vs amortization | ja | Differensen mellan tillgång och skuld, dvs. skillnaden mellan periodens avskrivningar och amorteringar – ger resultat- och skatteeffekt. |
| `debt_note_sum` | Summa långfristiga skulder | Total long-term liabilities | ja | Summa långfristiga leasingskulder (skuldnoten). |
| `debt_long_term` | Långfristig skuld | Long-term liability |  | Total långfristig leasingskuld. |
| `debt_short_term_incoming` | IB kortfristig skuld | OB short-term liability |  | Ingående balans för kortfristig skuld vid periodens början. |
| `debt_long_term_incoming` | IB långfristig skuld | OB long-term liability |  | Ingående balans för långfristig skuld vid periodens början. |
| `conversion_difference_material` | Omräkningsdifferens anskaffningsvärde | Translation difference acquisition value | ja | Omräkningsdifferens på materiella anläggningstillgångars anskaffningsvärde, dvs. effekten av att ingående och utgående balanser räknats om med olika valutakurser. |
| `conversion_difference_material_disposal` | Omräkningsdifferens | Translation difference | ja | Omräkningsdifferens på materiella anläggningstillgångars ackumulerade avskrivningar. |
| `conversion_difference_financial` | Omräkningsdifferens kontantinsatser | Translation difference cash contributions | ja | Omräkningsdifferens på kontantinsatser. |
| `conversion_difference_financial_disposal` | Omräkningsdifferens ack. avskrivningar | Translation difference on accumulated depreciation | ja | Omräkningsdifferens på kontantinsatsers ackumulerade avskrivningar. |
| `conversion_difference_debt` | Omräkningsdifferens skulder | Translation difference on liabilities | ja | Omräkningsdifferens på leasingskulderna. |
| `subsidiary_transfer_material_aquisition` | Byte intern/koncern anskaffning | Intra-group transfer acquisition value |  | Fusion: anskaffningsvärde som flyttats till (+) eller från (−) bolaget vid periodens ingång. |
| `subsidiary_transfer_material_depreciation` | Byte intern/koncern avskrivning | Intra-group transfer depreciation |  | Fusion: ackumulerade avskrivningar som flyttats till (+) eller från (−) bolaget vid periodens ingång. |
| `subsidiary_transfer_financial_aquisition` | Byte intern/koncern kontantinsats anskaffning | Intra-group transfer down payment acquisition |  | Fusion: kontantinsatsernas anskaffningsvärde som flyttats till eller från bolaget. |
| `subsidiary_transfer_financial_depreciation` | Byte intern/koncern kontantinsats avskrivning | Intra-group transfer down payment depreciation |  | Fusion: kontantinsatsernas avskrivningar som flyttats till eller från bolaget. |
| `subsidiary_transfer_debt` | Byte intern/koncern skuld | Intra-group transfer liability |  | Fusion: leasingskuld som flyttats till (+) eller från (−) bolaget vid periodens ingång. |
| `subsidiary_transfer_deferred_tax` | Byte intern/koncern uppskjuten skatt | Intra-group transfer deferred tax |  | Fusion: uppskjuten skattefordran som flyttats till eller från bolaget vid periodens ingång. |
| `subsidiary_transfer_balanced_result` | Byte intern/koncern balanserat resultat | Intra-group transfer retained earnings |  | Fusion: balanserat resultat som flyttats till eller från bolaget vid periodens ingång. |
| `subsidiary_equity_transfer` | Intern EK-överföring | Internal equity transfer | ja | Dotterbolagsbyte: intern EK-överföring, mellanskillnaden mellan överlåtna tillgångar och skulder. Debet (−) i det gamla bolaget, kredit (+) i det nya; rullas in i balanserat resultat nästa år. |
| `subsidiary_transfer_material_aquisition_in` | Byte intern/koncern anskaffning IB | Intra-group transfer acquisition value (opening) | ja | IB-raden vid byte/fusion: anskaffningsvärde som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_material_aquisition_out` | Byte intern/koncern anskaffning UB | Intra-group transfer acquisition value (closing) | ja | UB-raden vid byte/fusion: anskaffningsvärde som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_material_depreciation_in` | Byte intern/koncern avskrivning IB | Intra-group transfer depreciation (opening) | ja | IB-raden vid byte/fusion: ackumulerade avskrivningar som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_material_depreciation_out` | Byte intern/koncern avskrivning UB | Intra-group transfer depreciation (closing) | ja | UB-raden vid byte/fusion: ackumulerade avskrivningar som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_financial_aquisition_in` | Byte intern/koncern kontantinsats anskaffning IB | Intra-group transfer down payment acquisition (opening) | ja | IB-raden vid byte/fusion: kontantinsatsernas anskaffningsvärde som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_financial_aquisition_out` | Byte intern/koncern kontantinsats anskaffning UB | Intra-group transfer down payment acquisition (closing) | ja | UB-raden vid byte/fusion: kontantinsatsernas anskaffningsvärde som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_financial_depreciation_in` | Byte intern/koncern kontantinsats avskrivning IB | Intra-group transfer down payment depreciation (opening) | ja | IB-raden vid byte/fusion: kontantinsatsernas avskrivningar som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_financial_depreciation_out` | Byte intern/koncern kontantinsats avskrivning UB | Intra-group transfer down payment depreciation (closing) | ja | UB-raden vid byte/fusion: kontantinsatsernas avskrivningar som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_debt_in` | Byte intern/koncern skuld IB | Intra-group transfer liability (opening) | ja | IB-raden vid byte/fusion: leasingskuld som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_debt_out` | Byte intern/koncern skuld UB | Intra-group transfer liability (closing) | ja | UB-raden vid byte/fusion: leasingskuld som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_deferred_tax_in` | Byte intern/koncern uppskjuten skatt IB | Intra-group transfer deferred tax (opening) |  | IB-raden vid byte/fusion: uppskjuten skattefordran som kommer in i bolaget vid periodens ingång (positivt), noll i det bolag som lämnar. |
| `subsidiary_transfer_deferred_tax_out` | Byte intern/koncern uppskjuten skatt UB | Intra-group transfer deferred tax (closing) |  | UB-raden vid byte/fusion: uppskjuten skattefordran som lämnar bolaget vid periodens ingång (negativt), noll i det bolag som tar emot. |
| `subsidiary_transfer_balanced_result_in` | Byte intern/koncern balanserat resultat till bolag | Intra-group transfer retained earnings to company | ja | Till-raden vid byte/fusion: balanserat resultat som kommer in i bolaget vid periodens ingång, med sitt tecken (ett underskott är negativt). Noll i det bolag som lämnar. |
| `subsidiary_transfer_balanced_result_out` | Byte intern/koncern balanserat resultat från bolag | Intra-group transfer retained earnings from company | ja | Från-raden vid byte/fusion: balanserat resultat som lämnar bolaget vid periodens ingång, med omvänt tecken mot det mottagande bolaget. Noll i det bolag som tar emot. |
| `cash_flow_leasingfee` | Betalda ej kostnadsförda leasingavgifter | Paid but Not Expensed Lease Fees | ja | Leasingdelen av kassaflödet: betalda ej kostnadsförda leasingavgifter. |
| `payments_last_twelve_months` | Kovenantberäkning (LTM) - leasingbetalningar senaste 12 månader | Covenant calculation (LTM) - lease payments, last 12 months | ja | Summa för alla avtal: faktiskt utbetalda leasingavgifter de 12 månader som slutar på rapportdatum, oavsett rapportens längd. I förskott räknas betalningen den dag den gick ut, sista dagen i månaden före betalningsmånaden. Upplupen hyra, förskottssaldo och restvärde ingår inte. Nyckeltal för covenants. |
| `reclassification` |  |  | ja | Omklassificering på sammanfattningsnivå. |
| `new_aquisition_during_the_year` | Nyupptagna lån | New loans acquired | ja | Nyupptagna leasingskulder från avtal som startat under perioden (kassaflödets finansieringsdel). |
| `new_short_term_debt_during_the_year` | Netto vid årets utgång, kortfristig del | Net at year-end, short-term portion | ja | Netto vid årets utgång av nya skulder, kortfristig del. |
| `new_long_term_debt_during_the_year` | Netto vid årets utgång, långfristig del | Net at year-end, long-term portion | ja | Netto vid årets utgång av nya skulder, långfristig del. |
| `new_long_term_debt_from_start` | Nyupptagna lån, långfristig del | New loans acquired, long-term portion | ja | Nyupptagna skulder räknat från avtalets start, långfristig del. |
| `new_short_term_debt_from_start` | Nyupptagna lån, kortfristig del | New loans acquired, short-term portion | ja | Nyupptagna skulder räknat från avtalets start, kortfristig del. |
| `material_acquisition_asset` | Förvärvade tillgångar | Acquired assets | ja | Materiella anläggningstillgångar som tillkommit genom förvärv. |
| `financial_acquisition_downpayment` | Förvärvade tillgångar | Acquired assets | ja | Kontantinsatser som tillkommit genom förvärv. |
| `balanced_result_incoming` | Ingående Balanserat resultat | Opening Retained earnings | ja | Ingående balanserat resultat, dvs. ackumulerad resultateffekt från tidigare perioder i eget kapital. |
| `balanced_result_yearly` | Årets resultat | Result for the period | ja | Periodens resultat som tillförs det balanserade resultatet. |
| `balanced_result_conversion` | Omräkningsdifferens | Translation difference | ja | Omräkningsdifferens på det balanserade resultatet vid valutakonvertering. |
| `balanced_result_outgoing` | Utgående Balanserat resultat | Closing Retained earnings | ja | Utgående balanserat resultat på balansdagen. |
