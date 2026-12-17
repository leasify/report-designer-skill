# `trans` – översättningskoder

`[trans.<nyckel>]` byts mot texten på rapportens språk. Använd dem för rubriker och radetiketter
så att mallen fungerar på alla språk. Fast text går också bra, men översätts inte.

## Standardmallar (alla typer utom FORECAST)

| Kod | Svenska | Engelska |
|---|---|---|
| `[trans.intro.title]` | Intro | Introduction |
| `[trans.intro.date]` | Rapport uttagen | Report generated |
| `[trans.intro.period]` | Period | Period |
| `[trans.intro.meta]` | Meta-data | Metadata |
| `[trans.intro.currency_used]` | Valuta | Currency |
| `[trans.intro.currency.title]` | Valutakurser | Exchange rates |
| `[trans.intro.currency.from]` | Från valuta | From currency |
| `[trans.intro.currency.to]` | Till valuta | To currency |
| `[trans.intro.currency.from_name]` | Från valuta | From currency |
| `[trans.intro.currency.to_name]` | Till valuta | To currency |
| `[trans.intro.currency.provider]` | Källa för valutakurs | Exchange rate source |
| `[trans.intro.currency.average_pre]` | Fg. genomsnittskurs | Previous average exchange rate |
| `[trans.intro.currency.average]` | Genomsnittskurs | Average exchange rate |
| `[trans.intro.currency.balance_in_pre]` | Fg. ing. balanskurs | Previous opening balance exchange rate |
| `[trans.intro.currency.balance_in]` | Ingående balanskurs | Opening balance exchange rate |
| `[trans.intro.currency.balance_out_pre]` | Fg. utg. balanskurs | Previous closing balance exchange rate |
| `[trans.intro.currency.balance_out]` | Utgående balanskurs | Closing balance exchange rate |
| `[trans.intro.currency.mode]` | Valutaläge | Currency mode |
| `[trans.intro.currency.mode_label]` | Valutaläge | Currency mode |
| `[trans.intro.currency.contracts_without_rate]` | Avtal utan historisk kurs | Contracts without historical rate |
| `[trans.intro.template]` | Rapportmall | Report template |
| `[trans.intro.report.name]` | Rapportnamn | Report name |
| `[trans.intro.report.type]` | Rapporttyp | Report type |
| `[trans.intro.report.tax_month]` | Årsbokslutsmånad | Fiscal year-end month |
| `[trans.intro.report.close_date]` | Stängningsdatum | Closing date |
| `[trans.intro.report.close_date_friendly]` | Stängningsdatum (datum) | Closing date (date) |
| `[trans.intro.report.currency_convert]` | Valutakonvertering | Currency conversion |
| `[trans.intro.filters.title]` | Mallfilter | Template filters |
| `[trans.intro.filters.currency]` | Valuta | Currency |
| `[trans.intro.filters.cost_places]` | Kostnadsställen | Cost centres |
| `[trans.intro.filters.units]` | Enheter | Units |
| `[trans.intro.filters.categories]` | Kategorier | Categories |
| `[trans.intro.filters.contract_types]` | Avtalstyper | Contract types |
| `[trans.intro.filters.dimension1]` | Dimension 1 | Dimension 1 |
| `[trans.intro.filters.dimension2]` | Dimension 2 | Dimension 2 |
| `[trans.intro.filters.dimension3]` | Dimension 3 | Dimension 3 |
| `[trans.intro.filters.dimension4]` | Dimension 4 | Dimension 4 |
| `[trans.intro.filters.dimension5]` | Dimension 5 | Dimension 5 |
| `[trans.intro.period_start_previous]` | Periodstart | Period start |
| `[trans.intro.period_start]` | Periodslut | Period end |
| `[trans.intro.period_start_friendly]` | Startdatum | Start date |
| `[trans.intro.user]` | Användare | User |
| `[trans.intro.count]` | Antal | Count |
| `[trans.intro.counter]` | Räknare | Counter |
| `[trans.intro.standard_report]` | Standardrapport | Standard report |
| `[trans.intro.custom_report]` | Anpassad rapport | Custom report |
| `[trans.summary.title]` | Sammanfattning | Summary |
| `[trans.summary.change]` | Förändring | Change |
| `[trans.summary.operation_activity]` | Rörelseverksamheten | Operating Activity |
| `[trans.summary.operating_result]` | Rörelseresultatet | Operating Result |
| `[trans.summary.financial_activity]` | Finansieringsverksamheten | Financial Activity |
| `[trans.summary.note.cash_flow]` | Kassaflöde | Cash Flow |
| `[trans.summary.note.leasing]` | Not leasing | Note Leasing |
| `[trans.summary.note.material_asset]` | Not materiella anläggningstillgångar | Note Property, Plant and Equipment |
| `[trans.summary.note.downpayment]` | Not kontantinsatser (del av materiella anläggningstillgångar) | Note Cash Down Payments (part of Property, Plant and Equipment) |
| `[trans.summary.note.tax]` | Not skatt på årets resultat | Note Tax on the Year’s Result |
| `[trans.summary.note.tax_asset]` | Not uppskjuten skatteskuld | Note Deferred Tax Liability |
| `[trans.summary.note.access_assets]` | Not uppskjuten skatt på nyttjanderättstillgångar och leasingskulder | Note Deferred Tax on Right-of-Use Assets and Lease Liabilities |
| `[trans.summary.note.long_term]` | Not långfristiga skulder | Note Long-Term Debt |
| `[trans.summary.note.debt_financial]` | Not skulder till kreditinstitut | Note Liabilities to Credit Institutions |
| `[trans.summary.note.debt]` | Not skulder | Note Debts |
| `[trans.summary.note.closing]` | Not ställda säkerheter | Note Pledged Assets |
| `[trans.summary.note.during_the_year]` | Not nyupptagna lån | Note New Loans |
| `[trans.summary.note.balanced_result]` | Not Balanserat Resultat | Note Retained Earnings |
| `[trans.summary.leasing_fee]` | Leasingavgifter | Lease Fees |
| `[trans.summary.leasing_fees]` | Under året kostnadsförda leasingavgifter | Lease Fees Expensed During the Year |
| `[trans.summary.payments_last_twelve_months]` | Kovenantberäkning (LTM) - leasingbetalningar senaste 12 månader | Covenant calculation (LTM) - lease payments, last 12 months |
| `[trans.summary.cash_flow]` | Betalda ej kostnadsförda leasingavgifter | Paid but Not Expensed Lease Fees |
| `[trans.summary.cash_flow_leasingfee]` | Betalda ej kostnadsförda leasingavgifter | Paid but Not Expensed Lease Fees |
| `[trans.summary.cash_flow_not_paid]` | Tidigare förbetalda avgifter (del av kvartalshyror) | Previously Prepaid Fees (part of Quarterly Rentals) |
| `[trans.summary.cash_flow_correction]` | Korrigering tidigare förbetalda avgifter | Correction of Previously Prepaid Fees |
| `[trans.summary.debt_short_term]` | Betalning inom 1 år | Payment within 1 Year |
| `[trans.summary.debt_year_2]` | Betalning 1-2 år | Payment 1-2 Years |
| `[trans.summary.debt_year_3]` | Betalning 2-3 år | Payment 2-3 Years |
| `[trans.summary.debt_year_4]` | Betalning 3-4 år | Payment 3-4 Years |
| `[trans.summary.debt_year_5]` | Betalning 4-5 år | Payment 4-5 Years |
| `[trans.summary.debt_remaining_60]` | Betalning efter 5 år | Payment after 5 Years |
| `[trans.summary.debt_total]` | Total skuld | Total Debt |
| `[trans.summary.interest]` | Betald ränta | Paid Interest |
| `[trans.summary.amortisation]` | Amortering | Amortization |
| `[trans.summary.prepaid_leasing_fees]` | Förbetalda leasinghyror | Prepaid Lease Rentals |
| `[trans.summary.accrued_rents]` | Upplupen hyra | Accrued Rent |
| `[trans.summary.material_opening_accumulated_aquisition]` | Ingående ackumulerade anskaffningsvärden | Opening Accumulated Acquisition Values |
| `[trans.summary.material_revalue]` | Omvärdering | Revaluation |
| `[trans.summary.material_aquisition]` | Inköp | Purchases |
| `[trans.summary.material_disposals]` | Utrangeringar anskaffningsvärde | Disposals of Acquisition Values |
| `[trans.summary.material_closing_accumulated_aquisition]` | Utgående ackumulerade anskaffningsvärden | Closing Accumulated Acquisition Values |
| `[trans.summary.material_opening_accumulated_depreciation]` | Ingående ackumulerade avskrivningar | Opening Accumulated Depreciation |
| `[trans.summary.material_disposals_without_residual]` | Utrangeringar ack. avskrivningar | Disposals Acc. Depreciation |
| `[trans.summary.debt_disposals_without_residual]` | Utrangeringar ack. avskrivningar | Disposals Acc. Depreciation |
| `[trans.summary.material_depreciation]` | Avskrivningar | Depreciation |
| `[trans.summary.material_closing_accumulated_depreciation]` | Utgående ackumulerade avskrivningar | Closing Accumulated Depreciation |
| `[trans.summary.material_reclassification]` | Omklassificering | Reclassification |
| `[trans.summary.material_closing_book_value]` | Utgående bokfört värde anläggningstillgångar | Closing Book Value of Property, Plant and Equipment |
| `[trans.summary.financial_opening_accumulated_aquisition]` | Ingående ackumulerade anskaffningsvärden | Opening Accumulated Acquisition Values |
| `[trans.summary.financial_aquisition]` | Inköp | Purchases |
| `[trans.summary.financial_disposals]` | Utrangeringar kontantinsatser | Disposals of Cash Down Payments |
| `[trans.summary.financial_disposals_ffh]` | Utrangeringar kontantinsatser | Disposals of Cash Down Payments |
| `[trans.summary.financial_closing_accumulated_aquisition]` | Utgående ackumulerade anskaffningsvärden | Closing Accumulated Acquisition Values |
| `[trans.summary.financial_opening_accumulated_depreciation]` | Ingående ackumulerade avskrivningar | Opening accumulated depreciation |
| `[trans.summary.financial_depreciation]` | Avskrivningar | Depreciation |
| `[trans.summary.financial_disposals_without_residual]` | Utrangeringar ack. avskrivningar kontantinsatser | Disposals accumulated depreciation cash contributions |
| `[trans.summary.financial_closing_accumulated_depreciation]` | Utgående ackumulerade avskrivningar | Closing accumulated depreciation |
| `[trans.summary.financial_closing_book_value]` | Utgående bokfört värde kontantinsatser (del av anläggningstillgångar) | Closing book value cash contributions (part of fixed assets) |
| `[trans.summary.deferred_tax]` | Uppskjuten skatt | Deferred tax |
| `[trans.summary.deferred_tax_reconciliation]` | Varav skattejustering mot nettoskillnad RoU/skuld | Of which tax adjustment to net difference RoU/liability |
| `[trans.summary.deferred_tax_asset]` | Uppskjuten skattefordran avseende | Deferred tax asset regarding |
| `[trans.summary.deferred_tax_access_assets]` | Uppskjuten skatt på nyttjanderättstillgång | Deferred tax on right-of-use asset |
| `[trans.summary.deferred_tax_current_liabilities]` | Uppskjuten skatt på leasingskuld | Deferred tax on lease liability |
| `[trans.summary.debt_year_2_discounted]` | Förfaller senare än ett år men inom två år efter balansdagen | Due later than one year but within two years after the balance sheet date |
| `[trans.summary.debt_year_3_discounted]` | Förfaller senare än två år men inom tre år efter balansdagen | Due later than two years but within three years after the balance sheet date |
| `[trans.summary.debt_year_4_discounted]` | Förfaller senare än tre år men inom fyra år efter balansdagen | Due later than three years but within four years after the balance sheet date |
| `[trans.summary.debt_year_5_discounted]` | Förfaller senare än fyra år men inom fem år efter balansdagen | Due later than four years but within five years after the balance sheet date |
| `[trans.summary.debt_remaining_60_discounted]` | Förfaller senare än fem år efter balansdagen | Due later than five years after the balance sheet date |
| `[trans.summary.debt_note_sum]` | Summa långfristiga skulder | Total long-term liabilities |
| `[trans.summary.debt_deduction_year_2]` | Avdrag för betalda leasingavgifter senare än ett år men inom två år efter balansdagen | Deduction for paid lease payments later than one year but within two years after the balance sheet date |
| `[trans.summary.debt_deduction_year_3]` | Avdrag för betalda leasingavgifter senare än två år men inom tre år efter balansdagen | Deduction for paid lease payments later than two years but within three years after the balance sheet date |
| `[trans.summary.debt_deduction_year_4]` | Avdrag för betalda leasingavgifter senare än tre år men inom fyra år efter balansdagen | Deduction for paid lease payments later than three years but within four years after the balance sheet date |
| `[trans.summary.debt_deduction_year_5]` | Avdrag för betalda leasingavgifter senare än fyra år men inom fem år efter balansdagen | Deduction for paid lease payments later than four years but within five years after the balance sheet date |
| `[trans.summary.debt_deduction_remaining_60]` | Avdrag för betalda leasingavgifter senare än fem år efter balansdagen | Deduction for paid lease payments later than five years after the balance sheet date |
| `[trans.summary.debt_deduction_sum]` | Summa långfristiga skulder efter avdrag för betalda leasingavgifter | Total long-term liabilities after deduction for paid lease payments |
| `[trans.summary.debt_short_term_discounted]` | Kortfristiga skulder | Short-term liabilities |
| `[trans.summary.cash_flow_deduction]` | Avdrag för betalda leasingavgifter | Deduction for paid lease payments |
| `[trans.summary.debt_deduction_leasing_fee_sum]` | Summa kortfristiga skulder efter avdrag för betalda leasingavgifter | Total short-term liabilities after deduction for paid lease payments |
| `[trans.summary.debt_incoming]` | Ingående skulder inkl. förskottsbetalning | Incoming liabilities incl. advance payments |
| `[trans.summary.debt_disposals]` | Utrangeringar anskaffningsvärde | Disposals acquisition value |
| `[trans.summary.debt_outgoing]` | Utgående skulder | Outgoing liabilities |
| `[trans.summary.debt_outgoing_deduction]` | Utgående skulder efter avdrag för betalda leasingavgifter | Outgoing liabilities after deduction for paid lease payments |
| `[trans.summary.debt_assets_diff]` | Differens avskrivningar vs amorteringar | Difference depreciation vs amortization |
| `[trans.summary.closing_book_value]` | Ställda säkerheter avseende leasingavtal | Pledged collateral regarding lease agreements |
| `[trans.summary.debt_short_term_incoming]` | IB kortfristig skuld | OB short-term liability |
| `[trans.summary.debt_long_term_incoming]` | IB långfristig skuld | OB long-term liability |
| `[trans.summary.conversion_difference_material]` | Omräkningsdifferens anskaffningsvärde | Translation difference acquisition value |
| `[trans.summary.conversion_difference_material_disposal]` | Omräkningsdifferens | Translation difference |
| `[trans.summary.conversion_difference_financial]` | Omräkningsdifferens kontantinsatser | Translation difference cash contributions |
| `[trans.summary.conversion_difference_financial_disposal]` | Omräkningsdifferens ack. avskrivningar | Translation difference on accumulated depreciation |
| `[trans.summary.conversion_difference_debt]` | Omräkningsdifferens skulder | Translation difference on liabilities |
| `[trans.summary.new_aquisition_during_the_year]` | Nyupptagna lån | New loans acquired |
| `[trans.summary.new_short_term_debt_during_the_year]` | Netto vid årets utgång, kortfristig del | Net at year-end, short-term portion |
| `[trans.summary.new_long_term_debt_during_the_year]` | Netto vid årets utgång, långfristig del | Net at year-end, long-term portion |
| `[trans.summary.new_long_term_debt_from_start]` | Nyupptagna lån, långfristig del | New loans acquired, long-term portion |
| `[trans.summary.new_short_term_debt_from_start]` | Nyupptagna lån, kortfristig del | New loans acquired, short-term portion |
| `[trans.summary.debt_long_term]` | Långfristig skuld | Long-term liability |
| `[trans.summary.financial_acquisition_downpayment]` | Förvärvade tillgångar | Acquired assets |
| `[trans.summary.material_acquisition_asset]` | Förvärvade tillgångar | Acquired assets |
| `[trans.summary.material_acquisition_debt]` | Skulder från förvärv | Liabilities from acquisitions |
| `[trans.summary.balanced_result_incoming]` | Ingående Balanserat resultat | Opening Retained earnings |
| `[trans.summary.material_cash_contribution_reclassification]` | Omklassificering kontantinsats | Reclassification of down payment |
| `[trans.summary.material_cash_contribution_reclassification_depreciation]` | Omklassificering kontantinsats, avskrivning | Reclassification of down payment, depreciation |
| `[trans.summary.financial_cash_contribution_reclassification]` | Omklassificering kontantinsats | Reclassification of down payment |
| `[trans.summary.financial_cash_contribution_reclassification_depreciation]` | Omklassificering kontantinsats, avskrivning | Reclassification of down payment, depreciation |
| `[trans.summary.financial_cash_contribution_addition]` | Kontantinsats justerad i efterhand | Down payment adjusted afterwards |
| `[trans.summary.subsidiary_transfer_material_aquisition]` | Byte intern/koncern anskaffning | Intra-group transfer acquisition value |
| `[trans.summary.subsidiary_transfer_material_depreciation]` | Byte intern/koncern avskrivning | Intra-group transfer depreciation |
| `[trans.summary.subsidiary_transfer_financial_aquisition]` | Byte intern/koncern kontantinsats anskaffning | Intra-group transfer down payment acquisition |
| `[trans.summary.subsidiary_transfer_financial_depreciation]` | Byte intern/koncern kontantinsats avskrivning | Intra-group transfer down payment depreciation |
| `[trans.summary.subsidiary_transfer_debt]` | Byte intern/koncern skuld | Intra-group transfer liability |
| `[trans.summary.subsidiary_transfer_deferred_tax]` | Byte intern/koncern uppskjuten skatt | Intra-group transfer deferred tax |
| `[trans.summary.subsidiary_transfer_balanced_result]` | Byte intern/koncern balanserat resultat | Intra-group transfer retained earnings |
| `[trans.summary.subsidiary_equity_transfer]` | Intern EK-överföring | Internal equity transfer |
| `[trans.summary.subsidiary_transfer_material_aquisition_in]` | Byte intern/koncern anskaffning IB | Intra-group transfer acquisition value (opening) |
| `[trans.summary.subsidiary_transfer_material_aquisition_out]` | Byte intern/koncern anskaffning UB | Intra-group transfer acquisition value (closing) |
| `[trans.summary.subsidiary_transfer_material_depreciation_in]` | Byte intern/koncern avskrivning IB | Intra-group transfer depreciation (opening) |
| `[trans.summary.subsidiary_transfer_material_depreciation_out]` | Byte intern/koncern avskrivning UB | Intra-group transfer depreciation (closing) |
| `[trans.summary.subsidiary_transfer_financial_aquisition_in]` | Byte intern/koncern kontantinsats anskaffning IB | Intra-group transfer down payment acquisition (opening) |
| `[trans.summary.subsidiary_transfer_financial_aquisition_out]` | Byte intern/koncern kontantinsats anskaffning UB | Intra-group transfer down payment acquisition (closing) |
| `[trans.summary.subsidiary_transfer_financial_depreciation_in]` | Byte intern/koncern kontantinsats avskrivning IB | Intra-group transfer down payment depreciation (opening) |
| `[trans.summary.subsidiary_transfer_financial_depreciation_out]` | Byte intern/koncern kontantinsats avskrivning UB | Intra-group transfer down payment depreciation (closing) |
| `[trans.summary.subsidiary_transfer_debt_in]` | Byte intern/koncern skuld IB | Intra-group transfer liability (opening) |
| `[trans.summary.subsidiary_transfer_debt_out]` | Byte intern/koncern skuld UB | Intra-group transfer liability (closing) |
| `[trans.summary.subsidiary_transfer_deferred_tax_in]` | Byte intern/koncern uppskjuten skatt IB | Intra-group transfer deferred tax (opening) |
| `[trans.summary.subsidiary_transfer_deferred_tax_out]` | Byte intern/koncern uppskjuten skatt UB | Intra-group transfer deferred tax (closing) |
| `[trans.summary.subsidiary_transfer_balanced_result_in]` | Byte intern/koncern balanserat resultat till bolag | Intra-group transfer retained earnings to company |
| `[trans.summary.subsidiary_transfer_balanced_result_out]` | Byte intern/koncern balanserat resultat från bolag | Intra-group transfer retained earnings from company |
| `[trans.summary.balanced_result_yearly]` | Årets resultat | Result for the period |
| `[trans.summary.balanced_result_conversion]` | Omräkningsdifferens | Translation difference |
| `[trans.summary.balanced_result_outgoing]` | Utgående Balanserat resultat | Closing Retained earnings |
| `[trans.consolidation.title]` | Konsolideringsrapport | Consolidation Report |
| `[trans.consolidation.change]` | Förändring | Change |
| `[trans.consolidation.legal_entity]` | Juridisk person | Legal Entity |
| `[trans.consolidation.group_entity]` | Koncern | Group |
| `[trans.consolidation.adjustment_entity]` | Konsolidering | Consolidation |
| `[trans.consolidation.income_statement]` | Resultaträkning | Income Statement |
| `[trans.consolidation.leasing_fees]` | Leasingavgifter | Leasing Fees |
| `[trans.consolidation.depreciation]` | Avskrivningar | Depreciation |
| `[trans.consolidation.expensed_downpayment]` | Kostnadsförda kontantinsatser | Expensed down payments |
| `[trans.consolidation.interest]` | Betald ränta | Paid Interest |
| `[trans.consolidation.deferred_tax]` | Uppskjuten skatt | Deferred Tax |
| `[trans.consolidation.other_operating_income]` | Övrig rörelseintäkt | Other Operating Income |
| `[trans.consolidation.result]` | Resultat | Result |
| `[trans.consolidation.accounting]` | Balansräkning | Balance Sheet |
| `[trans.consolidation.access_rights]` | Nyttjanderättstillgång | Right of Use Asset |
| `[trans.consolidation.reclassification]` | Omklassificering | Reclassification |
| `[trans.consolidation.deferred_tax_assets]` | Uppskjuten skattefordran | Deferred Tax Assets |
| `[trans.consolidation.first_increased_rents]` | Första förhöjda hyror | First Increased Rents |
| `[trans.consolidation.prepaid_leasing_fees]` | Förutbetalda leasingavgifter | Prepaid Leasing Fees |
| `[trans.consolidation.accrued_rents]` | Upplupen hyra | Accrued Rent |
| `[trans.consolidation.cash]` | Kassa | Cash |
| `[trans.consolidation.sum_assets]` | Summa tillgångar | Total Assets |
| `[trans.consolidation.total_assets]` | Summa tillgångar | Total Assets |
| `[trans.consolidation.balanced_result]` | Balanserat resultat | Balanced Result |
| `[trans.consolidation.yearly_result]` | Årets resultat | Annual Result |
| `[trans.consolidation.translation_difference]` | Omräkningsdifferens | Translation Difference |
| `[trans.consolidation.exchange_difference_debt]` | Valutakursdifferens leasingskuld | Exchange difference lease liability |
| `[trans.consolidation.divestment]` | Avyttring * | Divestment * |
| `[trans.consolidation.subsidiary_equity_transfer]` | Intern EK-överföring | Internal equity transfer |
| `[trans.consolidation.long_term_debt]` | Långfristig skuld | Long-Term Debt |
| `[trans.consolidation.short_term_debt]` | Kortfristig skuld | Short-Term Debt |
| `[trans.consolidation.sum_debt]` | Summa eget kapital och skulder | Total Equity and Liabilities |
| `[trans.consolidation.total_equity_and_liabilities]` | Summa eget kapital och skulder | Total Equity and Liabilities |
| `[trans.consolidation.control_row]` | Kontrollrad | Control Row |
| `[trans.consolidation.booking]` | Bokning | Booking |
| `[trans.consolidation.debet]` | Debet | Debit |
| `[trans.consolidation.credit]` | Kredit | Credit |
| `[trans.consolidation.assets]` | Tillgångar | Assets |
| `[trans.consolidation.own]` | Eget kapital & skulder | Equity & Liabilities |
| `[trans.consolidation.balance]` | Balans | Balance |
| `[trans.consolidation.sum]` | Balans | Balance |
| `[trans.consolidation.local_gaap_improved]` | Local GAAP | Local GAAP |
| `[trans.consolidation.acquisition]` | Anskaffningsvärde | Acquisition Value |
| `[trans.consolidation.ack_depreciation]` | Ack. Avskrivning | Accum. Depreciation |
| `[trans.conversion.title]` | Omräkningsdifferens | Translation Difference |
| `[trans.conversion.conversion_diff]` | Omräkningsdifferens | Translation Difference |
| `[trans.conversion.group_entity]` | Koncern | Group Entity |
| `[trans.conversion.legal_entity]` | Juridisk person | Legal Entity |
| `[trans.conversion.current_period]` | Nuvarande period | Current Period |
| `[trans.conversion.previous_period]` | Föregående period | Previous Period |
| `[trans.conversion.balance_result]` | Ingående balanserat resultat | Opening Balance Result |
| `[trans.conversion.year_result]` | Periodens resultat | Period Result |
| `[trans.conversion.translation_difference]` | Omräkningsdifferens | Translation Difference |
| `[trans.contracts.title]` | Avtal | Contracts |
| `[trans.contracts.name]` | Kontraktsnamn | Contract name |
| `[trans.contracts.type]` | Avtalstyp | Contract type |
| `[trans.contracts.finance_company]` | Finansbolag | Finance company |
| `[trans.contracts.supplier_name]` | Leverantörsnamn | Supplier name |
| `[trans.contracts.username]` | Användarnamn | Username |
| `[trans.contracts.reference_number]` | Internt referensnummer | Internal reference number |
| `[trans.contracts.number]` | Avtalsnummer | Contract number |
| `[trans.contracts.company]` | Företag | Company |
| `[trans.contracts.unit]` | Avdelning | Department |
| `[trans.contracts.cost_place]` | Kostnadsställe | Cost center |
| `[trans.contracts.object_type]` | Tillgångstyp | Asset type |
| `[trans.contracts.start_date]` | Startdatum | Start date |
| `[trans.contracts.end_date]` | Slutdatum-avtal | End date - contract |
| `[trans.contracts.period_passed]` | Avverkad avtalstid | Elapsed contract term |
| `[trans.contracts.period_remaining]` | Kvarvarande avtalstid | Remaining contract term |
| `[trans.contracts.period_passed_depreciation]` | Avverkad avskrivningstid | Elapsed depreciation period |
| `[trans.contracts.period_remaining_depreciation]` | Kvarvarande avskrivningstid | Remaining depreciation period |
| `[trans.contracts.period_ended]` | Avslutades fg period? | Ended previous period? |
| `[trans.contracts.payment_periodicity]` | Betalningsperiodicitet | Payment frequency |
| `[trans.contracts.resulting_acquisition_value]` | Utg. ackumulerat anskaffningsvärde | Closing accumulated acquisition value |
| `[trans.contracts.entered_price]` | Inmatat pris | Entered price |
| `[trans.contracts.disposals]` | Utrangeringar | Disposals |
| `[trans.contracts.revalue]` | Omvärderingar | Revaluations |
| `[trans.contracts.revalue_reason]` | Orsak till omvärdering | Reason for revaluation |
| `[trans.contracts.starting_acquisition_value]` | Ing. ack. anskaffningsvärde | Opening accumulated acquisition value |
| `[trans.contracts.acquisition_during_the_year]` | Inköp under året | Additions during the year |
| `[trans.contracts.prepaid_charges]` | Förutbetalda avgifter | Prepaid charges |
| `[trans.contracts.residual_value]` | Restvärde | Residual value |
| `[trans.contracts.prepaid_leasingfees_period]` | Förskott | Prepayment |
| `[trans.contracts.leasing_fees]` | Leasingavgifter | Lease payments |
| `[trans.contracts.payments_last_twelve_months]` | Kovenantberäkning (LTM) - leasingbetalningar senaste 12 månader | Covenant calculation (LTM) - lease payments, last 12 months |
| `[trans.contracts.monthly_lease_fee]` | Månadsavgift (rapportperiodens sista månad) | Monthly lease fee (last month of the report period) |
| `[trans.contracts.prepaid_leasing_fees]` | Förbetalda leasinghyror | Prepaid lease payments |
| `[trans.contracts.accrued_rents]` | Upplupen hyra | Accrued rent |
| `[trans.contracts.interest_cost]` | Varav räntekostnad | of which interest expense |
| `[trans.contracts.amortisation_cost]` | Varav amortering | of which principal repayment |
| `[trans.contracts.undepreciated_prepaid_leasing_fees]` | Ej avskrivna förutbetalda leasingavgifter (omsättningstillgång) | Non-depreciated prepaid lease payments (current asset) |
| `[trans.contracts.facility_asset]` | Anläggningstillgång | Fixed asset |
| `[trans.contracts.facility_asset_disposal]` | Utrangering anläggningstillgång | Disposal fixed asset |
| `[trans.contracts.write_off_asset_during_period]` | Avskrivning tillgång under perioden | Depreciation of asset during period |
| `[trans.contracts.write_off_prepayed_leasing_fees_during_period]` | Avskrivning förutbetalda leasingavgifter under perioden | Depreciation of prepaid lease payments during period |
| `[trans.contracts.write_off_during_period]` | Avskrivning under perioden | Depreciation during period |
| `[trans.contracts.total_asset]` | Total tillgång | Total asset |
| `[trans.contracts.deposition_given]` | Lämnad deposition | Deposit paid |
| `[trans.contracts.in_ack_assets]` | Ingående ack. avskrivning tillgång | Opening accumulated depreciation asset |
| `[trans.contracts.prepaid_in_ack_assets]` | Ingående ack. avskrivning förutbetalda avgifter | Opening accumulated depreciation prepaid charges |
| `[trans.contracts.ingoing_accumulated_write_off]` | Ingående ackumulerad avskrivning | Opening accumulated depreciation |
| `[trans.contracts.ut_ack_assets]` | Utgående ack. avskrivning tillgång | Closing accumulated depreciation asset |
| `[trans.contracts.prepaid_ut_ack_assets]` | Utgående ack. avskrivning förutbetalda avgifter | Closing accumulated depreciation prepaid charges |
| `[trans.contracts.outgoing_accumulated_write_off]` | Utgående ackumulerad avskrivning | Closing accumulated depreciation |
| `[trans.contracts.remaining_debt_1_to_12_months]` | Kortfristig skuld 1-12 månader | Current liability 1–12 months |
| `[trans.contracts.remaining_debt_1_to_12_months_discounted]` | Kortfristig skuld 1-12 månader (diskonterat) | Current liability 1–12 months (discounted) |
| `[trans.contracts.long_term_debt]` | Långfristig skuld | Non-current liability |
| `[trans.contracts.long_term_debt_discounted]` | Långfristig skuld (diskonterat) | Non-current liability (discounted) |
| `[trans.contracts.long_term_debt_13_to_24_months]` | Långfristig skuld 13-24 månader | Non-current liability 13–24 months |
| `[trans.contracts.long_term_debt_25_to_36_months]` | Långfristig skuld 25-36 månader | Non-current liability 25–36 months |
| `[trans.contracts.long_term_debt_37_to_48_months]` | Långfristig skuld 37-48 månader | Non-current liability 37–48 months |
| `[trans.contracts.long_term_debt_49_to_60_months]` | Långfristig skuld 49-60 månader | Non-current liability 49–60 months |
| `[trans.contracts.long_term_debt_13_to_24_months_discounted]` | Långfristig skuld 13-24 månader (diskonterat) | Non-current liability 13–24 months (discounted) |
| `[trans.contracts.long_term_debt_25_to_36_months_discounted]` | Långfristig skuld 25-36 månader (diskonterat) | Non-current liability 25–36 months (discounted) |
| `[trans.contracts.long_term_debt_37_to_48_months_discounted]` | Långfristig skuld 37-48 månader (diskonterat) | Non-current liability 37–48 months (discounted) |
| `[trans.contracts.long_term_debt_49_to_60_months_discounted]` | Långfristig skuld 49-60 månader (diskonterat) | Non-current liability 49–60 months (discounted) |
| `[trans.contracts.remaining_debt_60_plus_months]` | Kvarvarande skuld 60+ månader | Remaining liability 60+ months |
| `[trans.contracts.remaining_debt_60_plus_months_discounted]` | Kvarvarande skuld 60+ månader (diskonterat) | Remaining liability 60+ months (discounted) |
| `[trans.contracts.interim_costs]` | Interimskostnader | Accrued expenses |
| `[trans.contracts.interest]` | Ränta | Interest |
| `[trans.contracts.short_term_debt_incoming]` | Ingående balans kortfristig skuld | Opening balance current liability |
| `[trans.contracts.long_term_debt_incoming]` | Ingående balans långfristig skuld | Opening balance non-current liability |
| `[trans.contracts.ingoing_debt]` | Ing. skuld | Op. debt |
| `[trans.contracts.outgoing_debt]` | Utg. skuld | Cl. debt |
| `[trans.contracts.tax_gross_asset]` | Uppskjuten skatt på tillgång | Deferred tax on asset |
| `[trans.contracts.tax_gross_debt]` | Uppskjuten skatt på skuld | Deferred tax on liability |
| `[trans.contracts.result_ended_contract]` | Resultat avslutade avtal | Result terminated contracts |
| `[trans.contracts.resulting_asset]` | Resultat tillgång | Result asset |
| `[trans.contracts.other_operating_income]` | Övrig rörelseintäkt | Other operating income |
| `[trans.contracts.difference_assets_and_debt]` | Differens tillgång & skuld | Difference asset & liability |
| `[trans.contracts.tax]` | Skatt | Tax |
| `[trans.contracts.deferred_tax]` | Uppskjuten skatt | Deferred tax |
| `[trans.contracts.incoming_deferred_tax]` | IB uppskjuten skatt | Opening balance deferred tax |
| `[trans.contracts.balances]` | Avtalet balanserar | The contract balances |
| `[trans.contracts.reclassification_facility_asset]` | Omklassificering anl. Tillgång | Reclassification fixed asset |
| `[trans.contracts.reclassification_ffh]` | Omklassificering kontantinsats | Reclassification initial direct cost |
| `[trans.contracts.disposals_facility_asset]` | Avyttring anl. Tillgång | Disposal fixed asset |
| `[trans.contracts.disposals_ffh]` | Avyttring kontantinsats | Disposal initial direct cost |
| `[trans.contracts.correction_payment_in_advance]` | Korrigering förskottsbet. | Adjustment advance payments |
| `[trans.contracts.correction_payment_in_arrears]` | Korrigering efterskottsbet. | Adjustment payments in arrears |
| `[trans.contracts.vat]` | Momsuppräkning % | VAT uplift % |
| `[trans.contracts.yearly_results]` | Årets resultat | Net income for the year |
| `[trans.contracts.yearly_results_after_tax]` | Årets resultat efter skatt | Net income for the year after tax |
| `[trans.contracts.balanced_tax]` | Balanserad skatt | Retained tax |
| `[trans.contracts.balanced_results]` | Balanserat resultat | Retained earnings |
| `[trans.contracts.balanced_results_after_tax]` | Balanserad resultat efter skatt | Retained earnings after tax |
| `[trans.contracts.currency]` | Valuta | Currency |
| `[trans.contracts.currency_prev]` | Ursprungsvaluta | Original currency |
| `[trans.contracts.dimension1]` | Dimension 1 | Dimension 1 |
| `[trans.contracts.dimension2]` | Dimension 2 | Dimension 2 |
| `[trans.contracts.dimension3]` | Dimension 3 | Dimension 3 |
| `[trans.contracts.dimension4]` | Dimension 4 | Dimension 4 |
| `[trans.contracts.dimension5]` | Dimension 5 | Dimension 5 |
| `[trans.contracts.extended_to_contract_id]` | Förlängd till avtal | Extended to contract |
| `[trans.contracts.extended_from_contract_id]` | Förlängd från avtal | Extended from contract |
| `[trans.contracts.rkrr5_index]` | Index | Index |
| `[trans.contracts.rkrr5_base_value]` | Startindex | Base index |
| `[trans.contracts.rkrr5_index_value]` | Aktuellt index | Current index |
| `[trans.contracts.rkrr5_change_in_percent]` | Indexjustering | Index adjustment |
| `[trans.contracts.rkrr5_leasing_fee_index_adjusted]` | Leasingavgift indexjusterad | Lease payment index-adjusted |
| `[trans.contracts.rkrr5_interest_index_adjusted]` | Räntekostnad indexjusterad | Interest expense index-adjusted |
| `[trans.contracts.rkrr5_index_adjusted_by_percent]` | Andel av hyran som justeras efter index | Portion of the rent adjusted by index |
| `[trans.contracts.rkrr5_classification]` | Klassificering | Classification |
| `[trans.contracts.calculate_as_acquisition]` | Förvärv | Treat as acquisition |
| `[trans.contracts.subsidiary_change]` | Dotterbolagsbyte | Subsidiary change |
| `[trans.contracts.subsidiary_fusion]` | Fusion | Merger |
| `[trans.contracts.translation_difference]` | Omräkningsdifferens | Translation difference |
| `[trans.contracts.exchange_difference_debt]` | Valutakursdifferens leasingskuld | Exchange difference lease liability |
| `[trans.contracts.translation_difference_incoming]` | Ingående omräkningsdifferens | Opening translation difference |
| `[trans.contracts.translation_difference_change]` | Förändring omräkningsdifferens | Change in translation difference |
| `[trans.contracts_ended.title]` | Avslutade tillgångar | Closed Assets |
| `[trans.contracts_ended.name]` | Kontraktsnamn | Contract Name |
| `[trans.contracts_ended.type]` | Avtalstyp | Agreement Type |
| `[trans.contracts_ended.finance_company]` | Finansbolag | Finance Company |
| `[trans.contracts_ended.supplier_name]` | Leverantörsnamn | Supplier Name |
| `[trans.contracts_ended.username]` | Användarnamn | Username |
| `[trans.contracts_ended.reference_number]` | Internt referensnummer | Internal Reference Number |
| `[trans.contracts_ended.number]` | Avtalsnummer | Contract Number |
| `[trans.contracts_ended.company]` | Företag | Company |
| `[trans.contracts_ended.unit]` | Avdelning | Department |
| `[trans.contracts_ended.cost_place]` | Kostnadsställe | Cost Center |
| `[trans.contracts_ended.dimension1]` | Dimension 1 | Dimension 1 |
| `[trans.contracts_ended.dimension2]` | Dimension 2 | Dimension 2 |
| `[trans.contracts_ended.dimension3]` | Dimension 3 | Dimension 3 |
| `[trans.contracts_ended.dimension4]` | Dimension 4 | Dimension 4 |
| `[trans.contracts_ended.dimension5]` | Dimension 5 | Dimension 5 |
| `[trans.contracts_ended.object_type]` | Tillgångstyp | Asset Type |
| `[trans.contracts_ended.start_date]` | Startdatum | Start Date |
| `[trans.contracts_ended.end_date]` | Slutdatum-avtal | End Date-Contract |
| `[trans.contracts_ended.period_passed]` | Avverkad avtalstid | Elapsed Contract Period |
| `[trans.contracts_ended.period_remaining]` | Kvarvarande avtalstid | Remaining Contract Period |
| `[trans.contracts_ended.period_passed_depreciation]` | Avverkad avskrivningstid | Elapsed Depreciation Period |
| `[trans.contracts_ended.period_remaining_depreciation]` | Kvarvarande avskrivningstid | Remaining Depreciation Period |
| `[trans.contracts_ended.period_ended]` | Avslutades fg period? | Ended Previous Period? |
| `[trans.contracts_ended.payment_periodicity]` | Betalningsperiodicitet | Payment Periodicity |
| `[trans.contracts_ended.resulting_acquisition_value]` | Utg. ackumulerat anskaffningsvärde | Outgoing Accumulated Acquisition Value |
| `[trans.contracts_ended.entered_price]` | Inmatat pris | Entered price |
| `[trans.contracts_ended.disposals]` | Utrangeringar | Disposals |
| `[trans.contracts_ended.revalue]` | Omvärderingar | Revaluation |
| `[trans.contracts_ended.revalue_reason]` | Orsak till omvärdering | Reason for Revaluation |
| `[trans.contracts_ended.starting_acquisition_value]` | Ing. ack. anskaffningsvärde | Incoming Accumulated Acquisition Value |
| `[trans.contracts_ended.acquisition_during_the_year]` | Inköp under året | Purchases During the Year |
| `[trans.contracts_ended.prepaid_charges]` | Förutbetalda avgifter | Prepaid Fees |
| `[trans.contracts_ended.residual_value]` | Restvärde | Residual Value |
| `[trans.contracts_ended.prepaid_leasingfees_period]` | Förskott | Advance Payment |
| `[trans.contracts_ended.leasing_fees]` | Leasingavgifter | Leasing Fees |
| `[trans.contracts_ended.payments_last_twelve_months]` | Kovenantberäkning (LTM) - leasingbetalningar senaste 12 månader | Covenant calculation (LTM) - lease payments, last 12 months |
| `[trans.contracts_ended.monthly_lease_fee]` | Månadsavgift (rapportperiodens sista månad) | Monthly lease fee (last month of the report period) |
| `[trans.contracts_ended.prepaid_leasing_fees]` | Förbetalda leasinghyror | Prepaid Leasing Rentals |
| `[trans.contracts_ended.accrued_rents]` | Upplupen hyra | Accrued Rent |
| `[trans.contracts_ended.interest_cost]` | Varav räntekostnad | Of Which Interest Cost |
| `[trans.contracts_ended.amortisation_cost]` | Varav amortering | Of Which Amortization |
| `[trans.contracts_ended.undepreciated_prepaid_leasing_fees]` | Ej avskrivna förutbetalda leasingavgifter (omsättningstillgång) | Undepreciated Prepaid Leasing Fees (Current Asset) |
| `[trans.contracts_ended.facility_asset]` | Anläggningstillgång | Fixed Asset |
| `[trans.contracts_ended.facility_asset_disposal]` | Utrangering anläggningstillgång | Disposal of Fixed Asset |
| `[trans.contracts_ended.write_off_asset_during_period]` | Avskrivning tillgång under perioden | Depreciation of Asset During the Period |
| `[trans.contracts_ended.write_off_prepayed_leasing_fees_during_period]` | Avskrivning förutbetalda leasingavgifter under perioden | Depreciation of Prepaid Leasing Fees During the Period |
| `[trans.contracts_ended.write_off_during_period]` | Avskrivning under perioden | Depreciation During the Period |
| `[trans.contracts_ended.total_asset]` | Total tillgång | Total Asset |
| `[trans.contracts_ended.deposition_given]` | Lämnad deposition | Deposit Given |
| `[trans.contracts_ended.in_ack_assets]` | Ingående ack. avskrivning tillgång | Incoming Accumulated Depreciation Asset |
| `[trans.contracts_ended.prepaid_in_ack_assets]` | Ingående ack. avskrivning förutbetalda avgifter | Incoming Accumulated Depreciation Prepaid Fees |
| `[trans.contracts_ended.ingoing_accumulated_write_off]` | Ingående ackumulerad avskrivning | Incoming Accumulated Depreciation |
| `[trans.contracts_ended.ut_ack_assets]` | Utgående ack. avskrivning tillgång | Outgoing Accumulated Depreciation Asset |
| `[trans.contracts_ended.prepaid_ut_ack_assets]` | Utgående ack. avskrivning förutbetalda avgifter | Outgoing Accumulated Depreciation Prepaid Fees |
| `[trans.contracts_ended.outgoing_accumulated_write_off]` | Utgående ackumulerad avskrivning | Outgoing Accumulated Depreciation |
| `[trans.contracts_ended.remaining_debt_1_to_12_months]` | Kortfristig skuld 1-12 månader | Short-term Debt 1-12 Months |
| `[trans.contracts_ended.remaining_debt_1_to_12_months_discounted]` | Kortfristig skuld 1-12 månader (diskonterat) | Short-term Debt 1-12 Months (Discounted) |
| `[trans.contracts_ended.long_term_debt]` | Långfristig skuld | Long-term Debt |
| `[trans.contracts_ended.long_term_debt_discounted]` | Långfristig skuld (diskonterat) | Long-term Debt (Discounted) |
| `[trans.contracts_ended.long_term_debt_13_to_24_months]` | Långfristig skuld 13-24 månader | Long-term Debt 13-24 Months |
| `[trans.contracts_ended.long_term_debt_25_to_36_months]` | Långfristig skuld 25-36 månader | Long-term Debt 25-36 Months |
| `[trans.contracts_ended.long_term_debt_37_to_48_months]` | Långfristig skuld 37-48 månader | Long-term Debt 37-48 Months |
| `[trans.contracts_ended.long_term_debt_49_to_60_months]` | Långfristig skuld 49-60 månader | Long-term Debt 49-60 Months |
| `[trans.contracts_ended.long_term_debt_13_to_24_months_discounted]` | Långfristig skuld 13-24 månader (diskonterat) | Long-term Debt 13-24 Months (Discounted) |
| `[trans.contracts_ended.long_term_debt_25_to_36_months_discounted]` | Långfristig skuld 25-36 månader (diskonterat) | Long-term Debt 25-36 Months (Discounted) |
| `[trans.contracts_ended.long_term_debt_37_to_48_months_discounted]` | Långfristig skuld 37-48 månader (diskonterat) | Long-term Debt 37-48 Months (Discounted) |
| `[trans.contracts_ended.long_term_debt_49_to_60_months_discounted]` | Långfristig skuld 49-60 månader (diskonterat) | Long-term Debt 49-60 Months (Discounted) |
| `[trans.contracts_ended.remaining_debt_60_plus_months]` | Kvarvarande skuld 60+ månader | Remaining Debt 60+ Months |
| `[trans.contracts_ended.remaining_debt_60_plus_months_discounted]` | Kvarvarande skuld 60+ månader (diskonterat) | Remaining Debt 60+ Months (Discounted) |
| `[trans.contracts_ended.interim_costs]` | Interimskostnader | Interim Costs |
| `[trans.contracts_ended.interest]` | Ränta | Interest |
| `[trans.contracts_ended.short_term_debt_incoming]` | Ingående balans kortfristig skuld | Incoming Balance Short-term Debt |
| `[trans.contracts_ended.long_term_debt_incoming]` | Ingående balans långfristig skuld | Incoming Balance Long-term Debt |
| `[trans.contracts_ended.tax_gross_asset]` | Uppskjuten skatt på tillgång | Deferred Tax on Asset |
| `[trans.contracts_ended.tax_gross_debt]` | Uppskjuten skatt på skuld | Deferred Tax on Debt |
| `[trans.contracts_ended.result_ended_contract]` | Resultat avslutade avtal | Result Ended Agreements |
| `[trans.contracts_ended.resulting_asset]` | Resultat tillgång | Resulting Asset |
| `[trans.contracts_ended.other_operating_income]` | Övrig rörelseintäkt | Other Operating Income |
| `[trans.contracts_ended.difference_assets_and_debt]` | Differens tillgång & skuld | Difference Asset & Debt |
| `[trans.contracts_ended.tax]` | Skatt | Tax |
| `[trans.contracts_ended.deferred_tax]` | Uppskjuten skatt | Deferred Tax |
| `[trans.contracts_ended.incoming_deferred_tax]` | IB uppskjuten skatt | Opening balance deferred tax |
| `[trans.contracts_ended.balances]` | Avtalet balanserar | Agreement Balances |
| `[trans.contracts_ended.reclassification_facility_asset]` | Omklassificering anl. Tillgång | Reclassification Fixed Asset |
| `[trans.contracts_ended.reclassification_ffh]` | Omklassificering kontantinsats | Reclassification Down Payment |
| `[trans.contracts_ended.disposals_facility_asset]` | Avyttring anl. Tillgång | Disposal Fixed Asset |
| `[trans.contracts_ended.disposals_ffh]` | Avyttring kontantinsats | Disposal Down Payment |
| `[trans.contracts_ended.correction_payment_in_advance]` | Korrigering förskottsbet. | Correction Advance Payment |
| `[trans.contracts_ended.correction_payment_in_arrears]` | Korrigering efterskottsbet. | Correction Arrears Payment |
| `[trans.contracts_ended.vat]` | Momsuppräkning % | VAT Rate % |
| `[trans.contracts_ended.yearly_results]` | Årets resultat | Annual Results |
| `[trans.contracts_ended.yearly_results_after_tax]` | Årets resultat efter skatt | Annual Results After Tax |
| `[trans.contracts_ended.balanced_tax]` | Balanserad skatt | Balanced Tax |
| `[trans.contracts_ended.balanced_results]` | Balanserat resultat | Balanced Results |
| `[trans.contracts_ended.balanced_results_after_tax]` | Balanserad resultat efter skatt | Balanced Results After Tax |
| `[trans.contracts_ended.currency]` | Valuta | Currency |
| `[trans.contracts_ended.currency_prev]` | Ursprungsvaluta | Original Currency |
| `[trans.contracts_ended.translation_difference]` | Omräkningsdifferens | Translation difference |
| `[trans.contracts_ended.exchange_difference_debt]` | Valutakursdifferens leasingskuld | Exchange difference lease liability |
| `[trans.contracts_ended.translation_difference_incoming]` | Ingående omräkningsdifferens | Opening translation difference |
| `[trans.contracts_ended.translation_difference_change]` | Förändring omräkningsdifferens | Change in translation difference |
| `[trans.contracts_ended.subsidiary_change]` | Dotterbolagsbyte | Subsidiary change |
| `[trans.contracts_ended.subsidiary_fusion]` | Fusion | Merger |
| `[trans.local_gaap.title]` | Local GAAP | Local GAAP |
| `[trans.local_gaap.change]` | Förändring | Change |
| `[trans.local_gaap.legal_entity]` | Juridisk person | Legal entity |
| `[trans.local_gaap.group_entity]` | Koncern | Group |
| `[trans.local_gaap.adjustment_entity]` | Konsolidering | Consolidation |
| `[trans.local_gaap.income_statement]` | Resultaträkning | Income statement |
| `[trans.local_gaap.leasing_fees]` | Leasingavgifter | Lease payments |
| `[trans.local_gaap.depreciation]` | Avskrivningar | Depreciation |
| `[trans.local_gaap.expensed_downpayment]` | Kostnadsförda kontantinsatser | Expensed down payments |
| `[trans.local_gaap.interest]` | Betald ränta | Interest paid |
| `[trans.local_gaap.deferred_tax]` | Uppskjuten skatt | Deferred tax |
| `[trans.local_gaap.other_operating_income]` | Övrig rörelseintäkt | Other operating income |
| `[trans.local_gaap.result]` | Resultat | Result |
| `[trans.local_gaap.accounting]` | Balansräkning | Balance sheet |
| `[trans.local_gaap.reclassification]` | Omklassificering | Reclassification |
| `[trans.local_gaap.deferred_tax_assets]` | Uppskjuten skattefordran | Deferred tax asset |
| `[trans.local_gaap.first_increased_rents]` | Första förhöjda hyror | Initial increased rents |
| `[trans.local_gaap.prepaid_leasing_fees]` | Förutbetalda leasingavgifter | Prepaid lease payments |
| `[trans.local_gaap.accrued_rents]` | Upplupen hyra | Accrued rent |
| `[trans.local_gaap.cash]` | Kassa | Cash |
| `[trans.local_gaap.sum_assets]` | Summa tillgångar | Total assets |
| `[trans.local_gaap.balanced_result]` | Balanserat resultat | Retained earnings |
| `[trans.local_gaap.yearly_result]` | Årets resultat | Profit for the year |
| `[trans.local_gaap.translation_difference]` | Omräkningsdifferens | Translation difference |
| `[trans.local_gaap.divestment]` | Avyttring * | Disposal * |
| `[trans.local_gaap.subsidiary_equity_transfer]` | Intern EK-överföring | Internal equity transfer |
| `[trans.local_gaap.long_term_debt]` | Långfristig skuld | Long-term debt |
| `[trans.local_gaap.short_term_debt]` | Kortfristig skuld | Short-term debt |
| `[trans.local_gaap.sum_debt]` | Summa eget kapital och skulder | Total equity and liabilities |
| `[trans.local_gaap.control_row]` | Kontrollrad | Control row |
| `[trans.local_gaap.booking]` | Bokning | Posting |
| `[trans.local_gaap.debet]` | Debet | Debit |
| `[trans.local_gaap.credit]` | Kredit | Credit |
| `[trans.local_gaap.assets]` | Tillgångar | Assets |
| `[trans.local_gaap.own]` | Eget kapital & skulder | Equity & liabilities |
| `[trans.local_gaap.balance]` | Balans | Balance |
| `[trans.local_gaap.local_gaap_improved]` | Local GAAP | Local GAAP |
| `[trans.local_gaap.acquisition]` | Anskaffningsvärde | Acquisition cost |
| `[trans.local_gaap.ack_depreciation]` | Ack. Avskrivning | Accumulated depreciation |
| `[trans.rkrr5.rkrr5_leasing_fees]` | Övriga avgifter (Index-justeringar) | Other fees (Index adjustments) |
| `[trans.rkrr5.rkrr5_interest]` | Övriga ränteutgifter mm | Other interest expenses, etc. |
| `[trans.translation_reserve.title]` | Not Omräkningsreserv | Note Translation Reserve |
| `[trans.translation_reserve.change]` | Förändring | Change |
| `[trans.translation_reserve.incoming]` | Ingående omräkningsreserv | Opening translation reserve |
| `[trans.translation_reserve.period_change]` | Årets omräkningsdifferens | Translation difference for the year |
| `[trans.translation_reserve.outgoing]` | Utgående omräkningsreserv | Closing translation reserve |
| `[trans.translation_reserve.reclassification]` | Omklassificering omräkningsreserv | Reclassification of translation reserve |
| `[trans.translation_reserve.outgoing_after_reclass]` | Utgående omräkningsreserv efter omklassificering | Closing translation reserve after reclassification |
| `[trans.currency.title]` | Valutakurser | Exchange rates |
| `[trans.currency.from]` | Från valuta | From currency |
| `[trans.currency.to]` | Till valuta | To currency |
| `[trans.currency.from_name]` | Från valuta | From currency |
| `[trans.currency.to_name]` | Till valuta | To currency |
| `[trans.currency.provider]` | Källa för valutakurs | Exchange rate source |
| `[trans.currency.average_pre]` | Fg. genomsnittskurs | Previous average exchange rate |
| `[trans.currency.average]` | Genomsnittskurs | Average exchange rate |
| `[trans.currency.balance_in_pre]` | Fg. ing. balanskurs | Previous opening balance exchange rate |
| `[trans.currency.balance_in]` | Ingående balanskurs | Opening balance exchange rate |
| `[trans.currency.balance_out_pre]` | Fg. utg. balanskurs | Previous closing balance exchange rate |
| `[trans.currency.balance_out]` | Utgående balanskurs | Closing balance exchange rate |
| `[trans.currency.mode]` | Valutaläge | Currency mode |
| `[trans.currency.mode_label]` | Valutaläge | Currency mode |
| `[trans.currency.contracts_without_rate]` | Avtal utan historisk kurs | Contracts without historical rate |

## Forecastmallar

I en mall av typen FORECAST ligger dessutom språkfilen `forecast` direkt under `trans`.

| Kod | Svenska | Engelska |
|---|---|---|
| `[trans.templates]` | Forecast-mallar | Forecast templates |
| `[trans.template]` | Forecastmall | Forecast template |
| `[trans.new_template]` | Skapa ny mall | Create new template |
| `[trans.template_standard_name]` | Standardmall forecast | Standard forecast template |
| `[trans.report_menu]` | Forecastrapporter | Forecast reports |
| `[trans.reports]` | Forecast-rapporter | Forecast reports |
| `[trans.reports_description]` | Forecast-rapporter visar hur avtalen påverkar kommande perioder. Skapa en ny rapport eller öppna en tidigare. | Forecast reports show how your contracts affect future periods. Create a new report or open an earlier one. |
| `[trans.report]` | Forecastrapport | Forecast report |
| `[trans.new_report]` | Ny forecastrapport | New forecast report |
| `[trans.owner]` | Ägare | Owner |
| `[trans.transponated]` | Transponerad utvisning | Transposed view |
| `[trans.transponated_help]` | Visar fält som rader i rapport. | Displays fields as rows in the report. |
| `[trans.split]` | Uppdelad utvisning | Split view |
| `[trans.split_help]` | Delar upp kontraktsberäkningarna utefter möjliga kombinationer;<br/>tillgång, kostnadsställe och avdelning. | Splits contract calculations by possible combinations;<br/>asset, cost center and department. |
| `[trans.percentage]` | Procentuppdelade värden | Percentage split values |
| `[trans.percentage_help]` | Kontraktsberäkningarna delas per given procent per split. | Contract calculations are allocated by the specified percentage per split. |
| `[trans.currency]` | Valuta | Currency |
| `[trans.base_currency]` | Basvaluta | Base currency |
| `[trans.currency_set]` | Valutaset | Currency set |
| `[trans.missing_permission]` | Modulen "Forecast" är inte aktiverad. Det går inte att skapa rapport. | The "Forecast" module is not enabled. It is not possible to create a report. |
| `[trans.account_names]` | Kontonamn | Account names |
| `[trans.account_numbers]` | Kontonummer | Account numbers |
| `[trans.type]` | Tillgångstyp | Asset type |
| `[trans.costplace]` | Kostnadsställe | Cost center |
| `[trans.unit]` | Avdelning | Department |
| `[trans.mixed_currencies]` | Blandade valutor | Mixed currencies |
| `[trans.not_the_same_currency]` | Valda avtal har inte samma valuta. Med "Forecast Plus" kan du blanda valutor för en forecast. Den licensen saknas för er. | The selected contracts are not in the same currency. With "Forecast Plus" you can mix currencies in a forecast. That license is not available for your account. |
| `[trans.no_currency_set_selected]` | För att kunna skapa en forecastrapport måste du välja ett valutaset för konvertering. | To create a forecast report you must select a currency set for conversion. |
| `[trans.contains_simple_contracts]` | Innehåller icke-redovisningsbara avtal | Contains non-accounting contracts |
| `[trans.contains_simple_contracts_help]` | Valda avtal innehåller övriga avtal som inte är för redovsining. Det går inte att skapa forecast med dessa avtal. | The selected contracts include contracts that are not for accounting. A forecast cannot be created with these contracts. |
| `[trans.no_periods]` | Avtal utan kontraktsberäkningar | Contracts without contract calculations |
| `[trans.no_periods_help]` | Valda avtal innehåller avtal som saknar kontraktsberäkningar. Det går inte att skapa forecast med dessa avtal. | The selected contracts include contracts that lack contract calculations. A forecast cannot be created with these contracts. |
| `[trans.period]` | Vald period | Selected period |
| `[trans.sheets.index]` | Forecastrapport | Forecast report |
| `[trans.sheets.total]` | Totalt | Total |
| `[trans.sheets.split]` | Uppdelat | Split |
| `[trans.sheets.contracts]` | Avtal | Contracts |
| `[trans.sheets.contracts_ended]` | Avslutade tillgångar | Terminated assets |
| `[trans.business_area]` | Affärsområde | Business area |
| `[trans.business_areas]` | Affärsområden | Business areas |
| `[trans.split_legend]` | Fördelning leasingavgift & avskrivningar över affärsområden | Allocation of lease payments & depreciation across business areas |
| `[trans.percent]` | Procent | Percent |
| `[trans.notification_message]` | Din forecast är färdig. | Your forecast is ready. Click here to download. |
| `[trans.notification_module]` | Forecast | Forecast |
| `[trans.notification_action]` | Du får en notis när din forecast är redo att hämtas! | You will be notified when your forecast is ready to download! |
| `[trans.contracts_not_in_range_of_date]` | Fel datumintervall | Invalid date range |
| `[trans.contracts_not_in_range_of_date_help]` | Valda avtal innehåller avtal som inte är i intervallet av vald period. Det går inte att skapa forecast med dessa avtal. | The selected contracts include contracts that are outside the selected period. A forecast cannot be created with these contracts. |
| `[trans.count]` | Antal avtal | Number of contracts |
| `[trans.start]` | Startar | Starts |
| `[trans.ends]` | Slutar | Ends |
| `[trans.created_by]` | Skapad av | Created by |
| `[trans.status]` | Status | Status |
| `[trans.ready]` | Klar | Ready |
| `[trans.creating]` | Skapar | Creating |
| `[trans.contract_name]` | Avtalsnamn | Contract name |
| `[trans.contract_number]` | Avtalsnummer | Contract number |
| `[trans.date]` | Rapport uttagen | Report generated |
| `[trans.forecast_report]` | Intro | Introduction |
| `[trans.forecast_periods]` | Totalt | Total |
| `[trans.forecast_contracts]` | Avtal | Contracts |
| `[trans.forecast_combinations]` | Uppdelat | Breakdown |
| `[trans.report_started]` | Forecast-rapport | Forecast report |
| `[trans.report_started_body]` | Din forecast är påbörjad. Du ser dess status i listan och det kan ta ganska lång tid beroende på antal avtal involverade. | Your forecast has started. You can see its status in the list, and it may take quite a long time depending on the number of contracts involved. |
| `[trans.no_create_access]` | Ej behörig | Not authorized |
| `[trans.no_create_access_help]` | Du har inte behörighet att skapa forecastrapporter. Kontakta administratör. | You do not have permission to create forecast reports. Please contact an administrator. |
| `[trans.no_contracts]` | Inga avtal | No contracts |
| `[trans.no_contracts_help]` | Urvalet innehåller inga avtal som går att ta ut forecast på. | The selection contains no contracts that a forecast can be created for. |
| `[trans.report_failed]` | Forecasten ":name" kunde inte skapas | The forecast ":name" could not be created |
| `[trans.source.label]` | Urval | Selection |
| `[trans.source.selection]` | Markerade avtal | Selected contracts |
| `[trans.source.report_template]` | Rapportmall | Report template |
| `[trans.source.list_view]` | Avtalslista | Contract list |
| `[trans.source.report_template_help]` | Samma avtal som rapporter med den här mallen tar med. | The same contracts that reports using this template include. |
| `[trans.source.user_view_label]` | Sparad vy | Saved view |
| `[trans.source.list_view_help]` | Samma avtal som vyn visar i avtalslistan när forecasten skapas. | The same contracts the view shows in the contract list when the forecast is created. |
| `[trans.source.removed]` | Borttagen | Removed |
| `[trans.currency_set_missing_currencies]` | Det saknas kurser för samtliga valutor.<br/>Kontrollera att valt valutaset har alla kurser för:  | Exchange rates are missing for all currencies.<br/>Make sure the selected currency set has all rates for:  |
