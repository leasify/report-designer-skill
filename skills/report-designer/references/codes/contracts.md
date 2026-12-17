# `contracts` – Avtal (en rad per avtal)

Arraykod: skriv `[contracts.<fält>]` ensam i en cell. Den expanderas nedåt med en rad per avtal.
Inget index och ingen nivå. Lägg rubrikraden ovanför och ingenting under.

| Fält | Etikett (sv) | Etikett (en) | I global mall | Förklaring |
|---|---|---|---|---|
| `id` |  |  |  | Avtalets interna identitet i systemet. Används för spårbarhet, inte i redovisningen. |
| `name` | Kontraktsnamn | Contract name | ja | Avtalets namn, för att kunna identifiera det leasade objektet. |
| `type` | Avtalstyp | Contract type | ja | Avtalstyp (t.ex. bil, fastighet, maskin). Styr ofta avskrivningstid och kontering. |
| `finance_company` | Finansbolag | Finance company | ja | Finansbolaget/leasegivaren, dvs. motparten i avtalet. |
| `supplier_name` | Leverantörsnamn | Supplier name | ja | Leverantören av det leasade objektet. |
| `username` | Användarnamn | Username | ja | Den person eller ansvarige som avtalet kopplats till internt. |
| `reference_number` | Internt referensnummer | Internal reference number | ja | Internt referensnummer för avtalet. |
| `number` | Avtalsnummer | Contract number | ja | Avtalsnumret, oftast leasegivarens nummer. |
| `company` | Företag | Company | ja | Den juridiska person (bolag) som avtalet tillhör – avgör i vilket bolag posterna hamnar. |
| `unit` | Avdelning | Department | ja | Avdelning som avtalet konteras på. |
| `cost_place` | Kostnadsställe | Cost center | ja | Kostnadsställe för intern uppföljning. |
| `dimension1` | Dimension 1 | Dimension 1 | ja | Fri redovisningsdimension 1 för gruppering och kontering. |
| `dimension2` | Dimension 2 | Dimension 2 | ja | Fri redovisningsdimension 2 för gruppering och kontering. |
| `dimension3` | Dimension 3 | Dimension 3 | ja | Fri redovisningsdimension 3 för gruppering och kontering. |
| `dimension4` | Dimension 4 | Dimension 4 |  | Fri redovisningsdimension 4 för gruppering och kontering. |
| `dimension5` | Dimension 5 | Dimension 5 |  | Fri redovisningsdimension 5 för gruppering och kontering. |
| `object_type` | Tillgångstyp | Asset type | ja | Typ av tillgång som leasas, vilket påverkar klassificering och nyttjandeperiod. |
| `start_date` | Startdatum | Start date | ja | Avtalets startdatum, dvs. när nyttjanderättstillgången och leasingskulden först redovisas. |
| `end_date` | Slutdatum-avtal | End date - contract | ja | Avtalets slutdatum. Tillsammans med startdatum bestämmer det leasingperioden och avskrivningstakten. |
| `period_passed` | Avverkad avtalstid | Elapsed contract term | ja | Hur stor del av avtalstiden som förflutit fram till balansdagen (antal månader). Visar hur långt in i avtalet man är. |
| `period_remaining` | Kvarvarande avtalstid | Remaining contract term | ja | Återstående avtalstid efter balansdagen, vilket styr storleken på kvarvarande skuld. |
| `period_passed_depreciation` | Avverkad avskrivningstid | Elapsed depreciation period | ja | Hur stor del av avskrivningstiden som förflutit – grunden för ackumulerade avskrivningar. |
| `period_remaining_depreciation` | Kvarvarande avskrivningstid | Remaining depreciation period | ja | Återstående avskrivningstid, dvs. hur länge tillgången ska fortsätta skrivas av. |
| `period_ended` | Avslutades fg period? | Ended previous period? | ja | Markerar om avtalet avslutades redan föregående period, vilket påverkar om det ska räknas med i innevarande period. |
| `payment_periodicity` | Betalningsperiodicitet | Payment frequency | ja | Hur ofta leasingavgiften betalas (månad, kvartal, år). Påverkar periodisering av förskott och upplupna belopp. |
| `resulting_acquisition_value` | Utg. ackumulerat anskaffningsvärde | Closing accumulated acquisition value | ja | Utgående ackumulerat anskaffningsvärde på nyttjanderättstillgången, dvs. det totala aktiverade värdet på balansdagen före avdrag för avskrivningar. Ingår i anläggningsregistret/noten. |
| `entered_price` | Inmatat pris | Entered price | ja |  |
| `disposals` | Utrangeringar | Disposals | ja | Anskaffningsvärde som tagits bort under perioden när avtal avslutats eller objekt utrangerats. |
| `revalue` | Omvärderingar | Revaluations | ja | Omvärdering av tillgång och skuld under perioden, t.ex. vid indexjustering, omförhandling eller ändrad leasingperiod. Justerar både nyttjanderätt och leasingskuld. |
| `revalue_reason` | Orsak till omvärdering | Reason for revaluation | ja | Textförklaring till varför en omvärdering gjorts – underlag för noter och revision. |
| `starting_acquisition_value` | Ing. ack. anskaffningsvärde | Opening accumulated acquisition value | ja | Ingående ackumulerat anskaffningsvärde, dvs. det aktiverade värdet vid periodens början. Utgångspunkten i anläggningsnoten. |
| `acquisition_during_the_year` | Inköp under året | Additions during the year | ja | Tillkommande anskaffningsvärde under perioden, dvs. nya avtal eller tillägg som aktiverats. |
| `prepaid_charges` | Förutbetalda avgifter | Prepaid charges | ja | Förutbetalda avgifter hänförliga till avtalet som ska periodiseras framåt. |
| `residual_value` | Restvärde | Residual value | ja | Det restvärde/garanterade restvärde som ingår i avtalet och påverkar både skuldens och tillgångens storlek. |
| `prepaid_leasingfees_period` | Förskott | Prepayment | ja | Förskottsbetalda leasingavgifter som hör till perioden – betalt men ännu inte kostnadsfört. |
| `leasing_fees` | Leasingavgifter | Lease payments | ja | Periodens kostnadsförda leasingavgifter för avtalet. Under IFRS 16 ersätts denna kostnad i RR av avskrivning plus ränta, men beloppet behövs för noter och kassaflöde. |
| `payments_last_twelve_months` | Kovenantberäkning (LTM) - leasingbetalningar senaste 12 månader | Covenant calculation (LTM) - lease payments, last 12 months | ja | Faktiskt utbetalda leasingavgifter de 12 månader som slutar på rapportdatum, oavsett rapportens längd. I förskott räknas betalningen den dag den gick ut, sista dagen i månaden före betalningsmånaden. Upplupen hyra, förskottssaldo och restvärde ingår inte. Nyckeltal för covenants. |
| `monthly_lease_fee` | Månadsavgift (rapportperiodens sista månad) | Monthly lease fee (last month of the report period) | ja | Leasingavgiften som kostnadsförs den sista månaden i rapportperioden enligt kontraktsberäkningen, inte betalningen. Har avtalet slutat under perioden visas dess sista månad. Med moms för momsavtal och i rapportens valuta. |
| `prepaid_leasing_fees` | Förbetalda leasinghyror | Prepaid lease payments | ja | Förbetalda leasinghyror som ligger kvar som tillgång i balansräkningen. |
| `accrued_rents` | Upplupen hyra | Accrued rent | ja | Upplupen hyra, dvs. kostnad som hör till perioden men ännu inte betalats (interimsskuld). |
| `interest_cost` | Varav räntekostnad | of which interest expense | ja | Den del av leasingavgiften som är räntekostnad, beräknad som leasingskulden gånger diskonteringsräntan. Redovisas som finansiell kostnad i resultaträkningen. |
| `amortisation_cost` | Varav amortering | of which principal repayment | ja | Den del av leasingavgiften som amorterar leasingskulden, dvs. minskar skulden i balansräkningen (inte en kostnad i RR). |
| `undepreciated_prepaid_leasing_fees` | Ej avskrivna förutbetalda leasingavgifter (omsättningstillgång) | Non-depreciated prepaid lease payments (current asset) | ja | Ej ännu avskrivna förutbetalda leasingavgifter som klassificeras som omsättningstillgång (kortfristig del). |
| `facility_asset` | Anläggningstillgång | Fixed asset | ja | Nyttjanderättstillgångens bokförda värde, dvs. den aktiverade rätten att använda objektet, redovisad som anläggningstillgång. |
| `facility_asset_disposal` | Utrangering anläggningstillgång | Disposal fixed asset | ja | Bortförd nyttjanderättstillgång vid avslut eller utrangering under perioden. |
| `write_off_asset_during_period` | Avskrivning tillgång under perioden | Depreciation of asset during period | ja | Periodens avskrivning på nyttjanderättstillgången, en kostnad i resultaträkningen som fördelar tillgångens värde över leasingperioden. |
| `write_off_prepayed_leasing_fees_during_period` | Avskrivning förutbetalda leasingavgifter under perioden | Depreciation of prepaid lease payments during period | ja | Periodens avskrivning av förutbetalda leasingavgifter (kontantinsats), som kostnadsförs i takt med nyttjandet. |
| `write_off_during_period` | Avskrivning under perioden | Depreciation during period | ja | Total avskrivning under perioden (nyttjanderätt plus förutbetalda avgifter) – summan av avskrivningskostnaden i RR. |
| `total_asset` | Total tillgång | Total asset | ja | Det totala tillgångsvärdet kopplat till avtalet (nyttjanderätt och tillhörande poster) på balansdagen. |
| `deposition_given` | Lämnad deposition | Deposit paid | ja | Lämnad deposition kopplad till avtalet, en fordran som redovisas separat från nyttjanderätten. |
| `in_ack_assets` | Ingående ack. avskrivning tillgång | Opening accumulated depreciation asset | ja | Ingående ackumulerade avskrivningar på nyttjanderättstillgången, dvs. summan av tidigare års avskrivningar vid periodens början. |
| `prepaid_in_ack_assets` | Ingående ack. avskrivning förutbetalda avgifter | Opening accumulated depreciation prepaid charges | ja | Ingående ackumulerade avskrivningar på förutbetalda avgifter vid periodens början. |
| `ingoing_accumulated_write_off` | Ingående ackumulerad avskrivning | Opening accumulated depreciation | ja | Total ingående ackumulerad avskrivning (tillgång och förutbetalda avgifter). |
| `ut_ack_assets` | Utgående ack. avskrivning tillgång | Closing accumulated depreciation asset | ja | Utgående ackumulerade avskrivningar på nyttjanderättstillgången på balansdagen. |
| `prepaid_ut_ack_assets` | Utgående ack. avskrivning förutbetalda avgifter | Closing accumulated depreciation prepaid charges | ja | Utgående ackumulerade avskrivningar på förutbetalda avgifter på balansdagen. |
| `outgoing_accumulated_write_off` | Utgående ackumulerad avskrivning | Closing accumulated depreciation | ja | Total utgående ackumulerad avskrivning. Anskaffningsvärde minus detta ger tillgångens bokförda värde. |
| `remaining_debt_1_to_12_months` | Kortfristig skuld 1-12 månader | Current liability 1–12 months | ja | Den del av leasingskulden som förfaller inom 12 månader (kortfristig skuld), uttryckt som nominella framtida betalningar (odiskonterat) för löptidsnoten. |
| `remaining_debt_1_to_12_months_discounted` | Kortfristig skuld 1-12 månader (diskonterat) | Current liability 1–12 months (discounted) | ja | Kortfristig leasingskuld inom 12 månader till nuvärde (diskonterat) – beloppet som faktiskt redovisas i balansräkningen. |
| `long_term_debt` | Långfristig skuld | Non-current liability | ja | Den del av leasingskulden som förfaller efter 12 månader (långfristig skuld), odiskonterat. |
| `long_term_debt_discounted` | Långfristig skuld (diskonterat) | Non-current liability (discounted) | ja | Långfristig leasingskuld till nuvärde (diskonterat) – beloppet i balansräkningen. |
| `long_term_debt_13_to_24_months` | Långfristig skuld 13-24 månader | Non-current liability 13–24 months | ja | Skuld som förfaller mellan 13 och 24 månader efter balansdagen (löptidsintervall i not), odiskonterat. |
| `long_term_debt_25_to_36_months` | Långfristig skuld 25-36 månader | Non-current liability 25–36 months | ja | Skuld som förfaller mellan 25 och 36 månader efter balansdagen, odiskonterat. |
| `long_term_debt_37_to_48_months` | Långfristig skuld 37-48 månader | Non-current liability 37–48 months | ja | Skuld som förfaller mellan 37 och 48 månader efter balansdagen, odiskonterat. |
| `long_term_debt_49_to_60_months` | Långfristig skuld 49-60 månader | Non-current liability 49–60 months | ja | Skuld som förfaller mellan 49 och 60 månader efter balansdagen, odiskonterat. |
| `long_term_debt_13_to_24_months_discounted` | Långfristig skuld 13-24 månader (diskonterat) | Non-current liability 13–24 months (discounted) | ja | Skuld 13-24 månader till nuvärde (diskonterat). |
| `long_term_debt_25_to_36_months_discounted` | Långfristig skuld 25-36 månader (diskonterat) | Non-current liability 25–36 months (discounted) | ja | Skuld 25-36 månader till nuvärde (diskonterat). |
| `long_term_debt_37_to_48_months_discounted` | Långfristig skuld 37-48 månader (diskonterat) | Non-current liability 37–48 months (discounted) | ja | Skuld 37-48 månader till nuvärde (diskonterat). |
| `long_term_debt_49_to_60_months_discounted` | Långfristig skuld 49-60 månader (diskonterat) | Non-current liability 49–60 months (discounted) | ja | Skuld 49-60 månader till nuvärde (diskonterat). |
| `remaining_debt_60_plus_months` | Kvarvarande skuld 60+ månader | Remaining liability 60+ months | ja | Skuld som förfaller senare än 60 månader efter balansdagen, odiskonterat. |
| `remaining_debt_60_plus_months_discounted` | Kvarvarande skuld 60+ månader (diskonterat) | Remaining liability 60+ months (discounted) | ja | Skuld senare än 60 månader till nuvärde (diskonterat). |
| `interim_costs` | Interimskostnader | Accrued expenses | ja | Interimskostnader kopplade till avtalet, dvs. periodiseringsposter mellan betalning och kostnad. |
| `interest` | Ränta | Interest | ja | Avtalets diskonteringsränta i procent (inte ett belopp). Räntan används för att nuvärdesberäkna leasingbetalningarna. |
| `short_term_debt_incoming` | Ingående balans kortfristig skuld | Opening balance current liability | ja | Ingående balans för den kortfristiga leasingskulden vid periodens början. |
| `long_term_debt_incoming` | Ingående balans långfristig skuld | Opening balance non-current liability | ja | Ingående balans för den långfristiga leasingskulden vid periodens början. |
| `ingoing_debt` | Ing. skuld | Op. debt | ja | Total ingående leasingskuld vid periodens början. Summeras upp till noten Skulder ingående. |
| `outgoing_debt` | Utg. skuld | Cl. debt | ja | Total utgående leasingskuld på balansdagen. Summeras upp till noten Skulder utgående. |
| `tax_gross_asset` | Uppskjuten skatt på tillgång | Deferred tax on asset | ja | Underlaget (brutto) för uppskjuten skatt hänförlig till nyttjanderättstillgången, dvs. den temporära skillnaden på tillgångssidan. |
| `tax_gross_debt` | Uppskjuten skatt på skuld | Deferred tax on liability | ja | Underlaget (brutto) för uppskjuten skatt hänförlig till leasingskulden, dvs. den temporära skillnaden på skuldsidan. |
| `result_ended_contract` | Resultat avslutade avtal | Result terminated contracts | ja | Resultateffekten när ett avtal avslutas i förtid, dvs. skillnaden mellan kvarvarande tillgång och skuld som löses upp. |
| `resulting_asset` | Resultat tillgång | Result asset |  | Resultateffekt hänförlig till tillgången. |
| `other_operating_income` | Övrig rörelseintäkt | Other operating income | ja | Övrig rörelseintäkt kopplad till avtalet, t.ex. vidarefakturering, som påverkar resultaträkningen. |
| `difference_assets_and_debt` | Differens tillgång & skuld | Difference asset & liability | ja | Skillnaden mellan nyttjanderättstillgångens och leasingskuldens bokförda värde. Eftersom de skrivs av respektive amorteras i olika takt uppstår en differens som ger resultateffekt. |
| `tax` | Skatt | Tax | ja | Aktuell (betald) skatt hänförlig till avtalet. |
| `deferred_tax` | Uppskjuten skatt | Deferred tax | ja | Uppskjuten skatt på den temporära skillnaden mellan tillgång och skuld. Förändras när differensen förändras över avtalets liv. |
| `balances` | Avtalet balanserar | The contract balances | ja | Anger om avtalet balanserar, dvs. om tillgångs- och skuldsidan går ihop inom rapportens tolerans. Ett verktyg för avstämning. |
| `yearly_results` | Årets resultat | Net income for the year | ja | Avtalets resultatpåverkan för perioden före skatt (avskrivning plus ränta jämfört med eventuella intäkter). |
| `yearly_results_after_tax` | Årets resultat efter skatt | Net income for the year after tax | ja | Avtalets resultatpåverkan för perioden efter uppskjuten och aktuell skatt. |
| `reclassification_facility_asset` | Omklassificering anl. Tillgång | Reclassification fixed asset | ja | Omklassificering av nyttjanderättstillgången, t.ex. flytt mellan kategorier i balansräkningen. |
| `reclassification_ffh` | Omklassificering kontantinsats | Reclassification initial direct cost | ja | Omklassificering av kontantinsats (första förhöjd hyra). |
| `disposals_facility_asset` | Avyttring anl. Tillgång | Disposal fixed asset | ja | Avyttring av nyttjanderättstillgången. |
| `disposals_ffh` | Avyttring kontantinsats | Disposal initial direct cost | ja | Avyttring av kontantinsats (första förhöjd hyra). |
| `correction_payment_in_advance` | Korrigering förskottsbet. | Adjustment advance payments | ja | Korrigering för förskottsbetalning, så att betalning och kostnad hamnar i rätt period. |
| `correction_payment_in_arrears` | Korrigering efterskottsbet. | Adjustment payments in arrears | ja | Korrigering för efterskottsbetalning, så att betalning och kostnad hamnar i rätt period. |
| `vat` | Momsuppräkning % | VAT uplift % | ja | Momsuppräkning i procent som tillämpats på avtalet. |
| `balanced_tax` | Balanserad skatt | Retained tax | ja | Ackumulerad (balanserad) skatt från tidigare perioder, dvs. det som förts vidare i eget kapital. |
| `balanced_results` | Balanserat resultat | Retained earnings | ja | Ackumulerat (balanserat) resultat före skatt från tidigare perioder. |
| `balanced_results_after_tax` | Balanserad resultat efter skatt | Retained earnings after tax | ja | Ackumulerat (balanserat) resultat efter skatt – effekten på eget kapital av tidigare perioders leasingredovisning. |
| `extended_to_contract_id` | Förlängd till avtal | Extended to contract |  | ID på det avtal som detta avtal förlängts till, för att kunna följa förlängningskedjor. |
| `ltm_only` |  |  |  |  |
| `currency` | Valuta | Currency | ja | Avtalets valuta i rapporten efter eventuell omräkning. |
| `currency_prev` | Ursprungsvaluta | Original currency | ja | Avtalets ursprungsvaluta innan omräkning. |
| `translation_difference` | Omräkningsdifferens | Translation difference |  |  |
| `translation_difference_incoming` | Ingående omräkningsdifferens | Opening translation difference |  |  |
| `translation_difference_change` | Förändring omräkningsdifferens | Change in translation difference |  |  |
| `exchange_difference_debt` | Valutakursdifferens leasingskuld | Exchange difference lease liability |  |  |
| `rkrr5_index` | Index | Index |  | RKR R5: det indexnummer/den indexserie som avtalets avgifter är kopplade till. |
| `rkrr5_base_value` | Startindex | Base index |  | RKR R5: startindex (basvärde) vid avtalets start, utgångspunkt för indexjustering. |
| `rkrr5_index_value` | Aktuellt index | Current index |  | RKR R5: aktuellt indexvärde på balansdagen. |
| `rkrr5_change_in_percent` | Indexjustering | Index adjustment |  | RKR R5: indexjusteringens storlek i procent (aktuellt index jämfört med startindex). |
| `rkrr5_leasing_fee_index_adjusted` | Leasingavgift indexjusterad | Lease payment index-adjusted |  | RKR R5: leasingavgiften efter indexjustering. |
| `rkrr5_interest_index_adjusted` | Räntekostnad indexjusterad | Interest expense index-adjusted |  | RKR R5: räntekostnaden efter indexjustering. |
| `rkrr5_classification` | Klassificering | Classification |  | RKR R5: avtalets klassificering enligt standarden. |
| `rkrr5_index_adjusted_by_percent` | Andel av hyran som justeras efter index | Portion of the rent adjusted by index |  | RKR R5: belopp justerat med indexprocenten. |
| `calculate_as_acquisition` | Förvärv | Treat as acquisition | ja | Anger om avtalet ska behandlas som ett förvärv i beräkningen i stället för en vanlig leasing. |
| `subsidiary_change` | Dotterbolagsbyte | Subsidiary change |  | Ja när avtalet har bytt dotterbolag med ett brytdatum, så att resultatet fram till bytet stannar i det gamla bolaget. |
| `subsidiary_fusion` | Fusion | Merger |  | Ja när avtalet ingår i en fusion: hela perioden med bytet redovisas i det nya bolaget. |
