# Mall: Forecastrapport NY (`FORECAST`)

Bara de flikar som inte hämtas från en del.

## Flik 1: [trans.sheets.index]

- fliknamn `[trans.sheets.index]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| B2 | `[report.name]` |  | font-weight:bold;font-size:x-large;background-color:#ffffff |
| B3 | `[report.template]` |  | background-color:#ffffff;font-size:large |
| B5 | `[report.company]` |  | background-color:#ffffff;font-size:large |
| B6 | `[report.user]` |  | background-color:#ffffff;font-size:large |
| B8 | `[trans.date]: [report.date]` |  | background-color:#ffffff;font-size:large |
| B9 | `[trans.period]: [report.PERIOD_START_FRIENDLY] - [report.period_start]` |  | background-color:#ffffff;font-size:large |
| B24 | `(bild)` |  | background-color:#ffffff;font-size:large |

## Flik 2: [trans.consolidation.title]

- fliknamn `[trans.consolidation.title]`, visas bara vid: ifrs

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[report.template]` |  | color:#ffffff;background-color:#4F758D;font-size:24px |
| B1 | `=IF('[TRANS.SHEETS.TOTAL]'!C1<>"",LEFT('[TRANS.SHEETS.TOTAL]'!C1,4)&"-"&MID('[TRANS.SHEETS.TOTAL]'!C1,6,2)&"-"&TEXT(DAY(EOMONTH(DATE(LEFT('[TRANS.SHEETS.TOTAL]'!C1,4),MID('[TRANS.SHEETS.TOTAL]'!C1,6,2),1),0)),"00"),"")` |  | color:#ffffff;background-color:#4F758D;text-align:right;font-size:24px |
| C1 | `=IF('[TRANS.SHEETS.TOTAL]'!D1<>"",LEFT('[TRANS.SHEETS.TOTAL]'!D1,4)&"-"&MID('[TRANS.SHEETS.TOTAL]'!D1,6,2)&"-"&TEXT(DAY(EOMONTH(DATE(LEFT('[TRANS.SHEETS.TOTAL]'!D1,4),MID('[TRANS.SHEETS.TOTAL]'!D1,6,2),1),0)),"00"),"")` |  | color:#ffffff;background-color:#4F758D;text-align:right;font-size:24px |
| D1–BH1 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A2 | `[trans.local_gaap.income_statement]` |  | border-bottom:1px solid black;font-size:16px |
| A3 | `[trans.local_gaap.leasing_fees]` |  |  |
| B3 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C12<>"",'[TRANS.SHEETS.TOTAL]'!C12,""),"")` | `# ##0` | text-align:right |
| C3 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D12<>"",'[TRANS.SHEETS.TOTAL]'!D12,""),"")` | `# ##0` | text-align:right |
| D3–BH3 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A4 | `[trans.local_gaap.depreciation]` |  |  |
| B4 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C17<>"",'[TRANS.SHEETS.TOTAL]'!C17,""),"")` | `# ##0` | text-align:right |
| C4 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D17<>"",'[TRANS.SHEETS.TOTAL]'!D17,""),"")` | `# ##0` | text-align:right |
| D4–BH4 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A5 | `[trans.local_gaap.interest]` |  |  |
| B5 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C15<>"",'[TRANS.SHEETS.TOTAL]'!C15,""),"")` | `# ##0` | text-align:right |
| C5 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D15<>"",'[TRANS.SHEETS.TOTAL]'!D15,""),"")` | `# ##0` | text-align:right |
| D5–BH5 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A6 | `[trans.local_gaap.deferred_tax]` |  |  |
| B6 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!C32<>"",-'[TRANS.SHEETS.TOTAL]'!C32,""),"")` | `# ##0` | text-align:right |
| C6 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D32<>"",-'[TRANS.SHEETS.TOTAL]'!D32,""),"")` | `# ##0` | text-align:right |
| D6–BH6 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A7 | `[trans.local_gaap.other_operating_income]` |  |  |
| B7 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C24<>"",-'[TRANS.SHEETS.TOTAL]'!C24,""),"")` | `# ##0` | text-align:right |
| C7 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D24<>"",-'[TRANS.SHEETS.TOTAL]'!D24,""),"")` | `# ##0` | text-align:right |
| D7–BH7 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A8 | `[trans.local_gaap.result]` |  | background-color:#FEB241;font-weight:bold |
| B8 | `=IF(SUM(B3:B7)<>0,SUM(B3:B7),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C8 | `=IF(SUM(C3:C7)<>0,SUM(C3:C7),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D8–BH8 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A10 | `[trans.local_gaap.accounting]` |  | border-bottom:1px solid black;font-size:16px |
| A11 | `[trans.consolidation.access_rights]` |  |  |
| B11 | `=IF('[TRANS.SHEETS.TOTAL]'!C2<>"",('[TRANS.SHEETS.TOTAL]'!C2+'[TRANS.SHEETS.TOTAL]'!C38)-('[TRANS.SHEETS.TOTAL]'!C19+'[TRANS.SHEETS.TOTAL]'!C39),"")` | `# ##0` | text-align:right |
| C11 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D2<>"",('[TRANS.SHEETS.TOTAL]'!D2+'[TRANS.SHEETS.TOTAL]'!D38)-('[TRANS.SHEETS.TOTAL]'!D19+'[TRANS.SHEETS.TOTAL]'!D39),""),"")` | `# ##0` | text-align:right |
| D11–BH11 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A12 | `[trans.local_gaap.reclassification]` |  |  |
| A13 | `[trans.local_gaap.deferred_tax_assets]` |  |  |
| B13 | `=IF('[TRANS.SHEETS.TOTAL]'!C34<>"",IF(OR($D$10="",$D$10="0",$D$10=0),-'[TRANS.SHEETS.TOTAL]'!C34,$C$10-B6),"")` | `# ##0` | text-align:right |
| C13 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D34<>"",IF(OR($D$10="",$D$10="0",$D$10=0),-'[TRANS.SHEETS.TOTAL]'!D34,B13-C6),""),"")` | `# ##0` | text-align:right |
| D13–BH13 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A14 | `[trans.local_gaap.first_increased_rents]` |  |  |
| B14 | `=-IF('[TRANS.SHEETS.TOTAL]'!C29<>"",'[TRANS.SHEETS.TOTAL]'!C29,"")` | `# ##0` | text-align:right |
| C14 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D29<>"",'[TRANS.SHEETS.TOTAL]'!D29,""),"")` | `# ##0` | text-align:right |
| D14–BH14 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A15 | `[trans.local_gaap.prepaid_leasing_fees]` |  |  |
| B15 | `=-IF('[TRANS.SHEETS.TOTAL]'!C9<>"",'[TRANS.SHEETS.TOTAL]'!C9,"")` | `# ##0` | text-align:right |
| C15 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D9<>"",'[TRANS.SHEETS.TOTAL]'!D9,""),"")` | `# ##0` | text-align:right |
| D15–BH15 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A16 | `[trans.local_gaap.accrued_rents]` |  |  |
| B16 | `=IF('[TRANS.SHEETS.TOTAL]'!C10<>"",'[TRANS.SHEETS.TOTAL]'!C10,"")` | `# ##0` | text-align:right |
| C16 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D10<>"",'[TRANS.SHEETS.TOTAL]'!D10,""),"")` | `# ##0` | text-align:right |
| D16–BH16 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A17 | `[trans.local_gaap.cash]` |  |  |
| B17 | `=IF(B11<>"",0+0,"")` | `# ##0` | text-align:right |
| C17 | `=IF(C11<>"",0+0,"")` | `# ##0` | text-align:right |
| D17–BH17 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A18 | `[trans.local_gaap.sum_assets]` |  | background-color:#FEB241;font-weight:bold |
| B18 | `=IF(SUM(B11:B17)<>0,SUM(B11:B17),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C18 | `=IF(SUM(C11:C17)<>0,SUM(C11:C17),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D18–BH18 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A20 | `[trans.local_gaap.balanced_result]` |  |  |
| B20 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C32<>"",IF(OR($D$19="",$D$19="0",$D$19=0),-'[TRANS.SHEETS.TOTAL]'!C36,$D$19),""),"")` | `# ##0` | text-align:right |
| C20 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D32<>"",IF(OR($D$19="",$D$19="0",$D$19=0),-'[TRANS.SHEETS.TOTAL]'!D36,$D$19+B21),""),"")` | `# ##0` | text-align:right |
| D20–BH20 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A21 | `[trans.local_gaap.yearly_result]` |  |  |
| B21 | `=IF(B8<>"",-B8,"")` | `# ##0` | text-align:right |
| C21 | `=IF(C8<>"",-C8,"")` | `# ##0` | text-align:right |
| D21–BH21 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A22 | `[trans.local_gaap.translation_difference]` |  |  |
| A23 | `[trans.local_gaap.divestment]` |  |  |
| A24 | `[trans.local_gaap.long_term_debt]` |  |  |
| B24 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C7<>"",-'[TRANS.SHEETS.TOTAL]'!C7+(('[TRANS.SHEETS.TOTAL]'!C7/('[TRANS.SHEETS.TOTAL]'!C6+'[TRANS.SHEETS.TOTAL]'!C7))*B15),""),"")` | `# ##0` | text-align:right |
| C24 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D7<>"",-'[TRANS.SHEETS.TOTAL]'!D7+(('[TRANS.SHEETS.TOTAL]'!D7/('[TRANS.SHEETS.TOTAL]'!D6+'[TRANS.SHEETS.TOTAL]'!D7))*C15),""),"")` | `# ##0` | text-align:right |
| D24–BH24 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A25 | `[trans.local_gaap.short_term_debt]` |  |  |
| B25 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C6<>"",-'[TRANS.SHEETS.TOTAL]'!C6+(('[TRANS.SHEETS.TOTAL]'!C6/('[TRANS.SHEETS.TOTAL]'!C6+'[TRANS.SHEETS.TOTAL]'!C7))*B15),""),"")` | `# ##0` | text-align:right |
| C25 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D6<>"",-'[TRANS.SHEETS.TOTAL]'!D6+(('[TRANS.SHEETS.TOTAL]'!D6/('[TRANS.SHEETS.TOTAL]'!D6+'[TRANS.SHEETS.TOTAL]'!D7))*C15),""),"")` | `# ##0` | text-align:right |
| D25–BH25 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A26 | `[trans.local_gaap.sum_debt]` |  | background-color:#FEB241;font-weight:bold |
| B26 | `=IF(SUM(B20:B25)<>0,SUM(B20:B25),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C26 | `=IF(SUM(C20:C25)<>0,SUM(C20:C25),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D26–BH26 | *samma formel, förskjuten en kolumn i taget* |  |  |

## Flik 3: [trans.local_gaap.title]

- fliknamn `[trans.local_gaap.title]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[report.template]` |  | color:#ffffff;background-color:#4F758D;font-size:24px |
| B1 | `=IF('[TRANS.SHEETS.TOTAL]'!C1<>"",LEFT('[TRANS.SHEETS.TOTAL]'!C1,4)&"-"&MID('[TRANS.SHEETS.TOTAL]'!C1,6,2)&"-"&TEXT(DAY(EOMONTH(DATE(LEFT('[TRANS.SHEETS.TOTAL]'!C1,4),MID('[TRANS.SHEETS.TOTAL]'!C1,6,2),1),0)),"00"),"")` |  | color:#ffffff;background-color:#4F758D;text-align:right;font-size:24px |
| C1 | `=IF('[TRANS.SHEETS.TOTAL]'!D1<>"",LEFT('[TRANS.SHEETS.TOTAL]'!D1,4)&"-"&MID('[TRANS.SHEETS.TOTAL]'!D1,6,2)&"-"&TEXT(DAY(EOMONTH(DATE(LEFT('[TRANS.SHEETS.TOTAL]'!D1,4),MID('[TRANS.SHEETS.TOTAL]'!D1,6,2),1),0)),"00"),"")` |  | color:#ffffff;background-color:#4F758D;text-align:right;font-size:24px |
| D1–BH1 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A2 | `[trans.local_gaap.income_statement]` |  | border-bottom:1px solid black;font-size:16px |
| A3 | `[trans.local_gaap.leasing_fees]` |  |  |
| B3 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C12<>"",'[TRANS.SHEETS.TOTAL]'!C12+'[TRANS.SHEETS.TOTAL]'!C27,""),"")` | `# ##0` | text-align:right |
| C3 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D12<>"",'[TRANS.SHEETS.TOTAL]'!D12+'[TRANS.SHEETS.TOTAL]'!D27,""),"")` | `# ##0` | text-align:right |
| D3–BH3 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A4 | `[trans.local_gaap.depreciation]` |  |  |
| B4 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C17<>"",'[TRANS.SHEETS.TOTAL]'!C17-'[TRANS.SHEETS.TOTAL]'!C27,""),"")` | `# ##0` | text-align:right |
| C4 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D17<>"",'[TRANS.SHEETS.TOTAL]'!D17-'[TRANS.SHEETS.TOTAL]'!D27,""),"")` | `# ##0` | text-align:right |
| D4–BH4 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A5 | `[trans.local_gaap.interest]` |  |  |
| B5 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C15<>"",'[TRANS.SHEETS.TOTAL]'!C15,""),"")` | `# ##0` | text-align:right |
| C5 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D15<>"",'[TRANS.SHEETS.TOTAL]'!D15,""),"")` | `# ##0` | text-align:right |
| D5–BH5 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A6 | `[trans.local_gaap.deferred_tax]` |  |  |
| B6 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!C32<>"",-'[TRANS.SHEETS.TOTAL]'!C32,""),"")` | `# ##0` | text-align:right |
| C6 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D32<>"",-'[TRANS.SHEETS.TOTAL]'!D32,""),"")` | `# ##0` | text-align:right |
| D6–BH6 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A7 | `[trans.local_gaap.other_operating_income]` |  |  |
| B7 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C24<>"",-'[TRANS.SHEETS.TOTAL]'!C24,""),"")` | `# ##0` | text-align:right |
| C7 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D24<>"",-'[TRANS.SHEETS.TOTAL]'!D24,""),"")` | `# ##0` | text-align:right |
| D7–BH7 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A8 | `[trans.local_gaap.result]` |  | background-color:#FEB241;font-weight:bold |
| B8 | `=IF(SUM(B3:B7)<>0,SUM(B3:B7),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C8 | `=IF(SUM(C3:C7)<>0,SUM(C3:C7),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D8–BH8 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A10 | `[trans.local_gaap.accounting]` |  | border-bottom:1px solid black;font-size:16px |
| A11 | `[trans.local_gaap.acquisition]` |  |  |
| B11 | `=IF('[TRANS.SHEETS.TOTAL]'!C2<>"",'[TRANS.SHEETS.TOTAL]'!C2+'[TRANS.SHEETS.TOTAL]'!C38,"")` | `# ##0` | text-align:right |
| C11 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D2<>"",'[TRANS.SHEETS.TOTAL]'!D2+'[TRANS.SHEETS.TOTAL]'!D38,""),"")` | `# ##0` | text-align:right |
| D11–BH11 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A12 | `[trans.local_gaap.ack_depreciation]` |  |  |
| B12 | `=-IF('[TRANS.SHEETS.TOTAL]'!C19<>"",'[TRANS.SHEETS.TOTAL]'!C19+'[TRANS.SHEETS.TOTAL]'!C39,"")` | `# ##0` | text-align:right |
| C12 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D19<>"",'[TRANS.SHEETS.TOTAL]'!D19+'[TRANS.SHEETS.TOTAL]'!D39,""),"")` | `# ##0` | text-align:right |
| D12–BH12 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A13 | `[trans.local_gaap.reclassification]` |  |  |
| A14 | `[trans.local_gaap.deferred_tax_assets]` |  |  |
| B14 | `=IF('[TRANS.SHEETS.TOTAL]'!C34<>"",IF(OR($D$10="",$D$10="0",$D$10=0),-'[TRANS.SHEETS.TOTAL]'!C34,$C$10-B6),"")` | `# ##0` | text-align:right |
| C14 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D34<>"",IF(OR($D$10="",$D$10="0",$D$10=0),-'[TRANS.SHEETS.TOTAL]'!D34,B14-C6),""),"")` | `# ##0` | text-align:right |
| D14–BH14 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A15 | `[trans.local_gaap.first_increased_rents]` |  |  |
| B15 | `=-IF('[TRANS.SHEETS.TOTAL]'!C29<>"",'[TRANS.SHEETS.TOTAL]'!C29,"")` | `# ##0` | text-align:right |
| C15 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D29<>"",'[TRANS.SHEETS.TOTAL]'!D29,""),"")` | `# ##0` | text-align:right |
| D15–BH15 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A16 | `[trans.local_gaap.prepaid_leasing_fees]` |  |  |
| B16 | `=-IF('[TRANS.SHEETS.TOTAL]'!C9<>"",'[TRANS.SHEETS.TOTAL]'!C9,"")` | `# ##0` | text-align:right |
| C16 | `=IFERROR(-IF('[TRANS.SHEETS.TOTAL]'!D9<>"",'[TRANS.SHEETS.TOTAL]'!D9,""),"")` | `# ##0` | text-align:right |
| D16–BH16 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A17 | `[trans.local_gaap.accrued_rents]` |  |  |
| B17 | `=IF('[TRANS.SHEETS.TOTAL]'!C10<>"",'[TRANS.SHEETS.TOTAL]'!C10,"")` | `# ##0` | text-align:right |
| C17 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D10<>"",'[TRANS.SHEETS.TOTAL]'!D10,""),"")` | `# ##0` | text-align:right |
| D17–BH17 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A18 | `[trans.local_gaap.cash]` |  |  |
| B18 | `=IF(B11<>"",0+0,"")` | `# ##0` | text-align:right |
| C18 | `=IF(C11<>"",0+0,"")` | `# ##0` | text-align:right |
| D18–BH18 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A19 | `[trans.local_gaap.sum_assets]` |  | background-color:#FEB241;font-weight:bold |
| B19 | `=IF(SUM(B11:B18)<>0,SUM(B11:B18),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C19 | `=IF(SUM(C11:C18)<>0,SUM(C11:C18),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D19–BH19 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A21 | `[trans.local_gaap.balanced_result]` |  |  |
| B21 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C32<>"",IF(OR($D$20="",$D$20="0",$D$20=0),-'[TRANS.SHEETS.TOTAL]'!C36,$D$20),""),"")` | `# ##0` | text-align:right |
| C21 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D36<>"",IF(OR($D$20="",$D$20="0",$D$20=0),-'[TRANS.SHEETS.TOTAL]'!D36,$D$20+B22),""),"")` | `# ##0` | text-align:right |
| D21–BH21 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A22 | `[trans.local_gaap.yearly_result]` |  |  |
| B22 | `=IF(B8<>"",-B8,"")` | `# ##0` | text-align:right |
| C22 | `=IF(C8<>"",-C8,"")` | `# ##0` | text-align:right |
| D22–BH22 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A23 | `[trans.local_gaap.translation_difference]` |  |  |
| A24 | `[trans.local_gaap.divestment]` |  |  |
| A25 | `[trans.local_gaap.long_term_debt]` |  |  |
| B25 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C7<>"",-'[TRANS.SHEETS.TOTAL]'!C7+(('[TRANS.SHEETS.TOTAL]'!C7/('[TRANS.SHEETS.TOTAL]'!C6+'[TRANS.SHEETS.TOTAL]'!C7))*B16),""),"")` | `# ##0` | text-align:right |
| C25 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D7<>"",-'[TRANS.SHEETS.TOTAL]'!D7+(('[TRANS.SHEETS.TOTAL]'!D7/('[TRANS.SHEETS.TOTAL]'!D6+'[TRANS.SHEETS.TOTAL]'!D7))*C16),""),"")` | `# ##0` | text-align:right |
| D25–BH25 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A26 | `[trans.local_gaap.short_term_debt]` |  |  |
| B26 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!C6<>"",-'[TRANS.SHEETS.TOTAL]'!C6+(('[TRANS.SHEETS.TOTAL]'!C6/('[TRANS.SHEETS.TOTAL]'!C6+'[TRANS.SHEETS.TOTAL]'!C7))*B16),""),"")` | `# ##0` | text-align:right |
| C26 | `=IFERROR(IF('[TRANS.SHEETS.TOTAL]'!D6<>"",-'[TRANS.SHEETS.TOTAL]'!D6+(('[TRANS.SHEETS.TOTAL]'!D6/('[TRANS.SHEETS.TOTAL]'!D6+'[TRANS.SHEETS.TOTAL]'!D7))*C16),""),"")` | `# ##0` | text-align:right |
| D26–BH26 | *samma formel, förskjuten en kolumn i taget* |  |  |
| A27 | `[trans.local_gaap.sum_debt]` |  | background-color:#FEB241;font-weight:bold |
| B27 | `=IF(SUM(B21:B26)<>0,SUM(B21:B26),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| C27 | `=IF(SUM(C21:C26)<>0,SUM(C21:C26),"")` | `# ##0` | font-weight:bold;background-color:#FEB241;text-align:right |
| D27–BH27 | *samma formel, förskjuten en kolumn i taget* |  |  |

## Flik 4: [trans.sheets.total]

- fliknamn `[trans.sheets.total]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[trans.account_numbers]` |  |  |
| B1 | `[trans.account_names]` |  |  |
| C1 | `[periods.headings]` |  |  |
| A2 | `[periods.accounts]` |  |  |
| B2 | `[periods.labels]` |  |  |
| C2 | `[periods.values]` | `# ##0.00` |  |

## Flik 5: [trans.sheets.split]

- fliknamn `[trans.sheets.split]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[trans.account_numbers]` |  |  |
| B1 | `[trans.account_names]` |  |  |
| C1 | `[trans.type]` |  |  |
| D1 | `[trans.costplace]` |  |  |
| E1 | `[trans.unit]` |  |  |
| F1 | `[combinations.headings]` |  |  |
| A2 | `[combinations.accounts]` |  |  |
| B2 | `[combinations.labels]` |  |  |
| C2 | `[combinations.objects]` |  |  |
| D2 | `[combinations.costplaces]` |  |  |
| E2 | `[combinations.units]` |  |  |
| F2 | `[combinations.values]` | `# ##0.00` |  |

## Flik 6: [trans.sheets.contracts]

- fliknamn `[trans.sheets.contracts]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[trans.contract_name]` |  |  |
| B1 | `[trans.contract_number]` |  |  |
| C1 | `[trans.type]` |  |  |
| D1 | `[trans.costplace]` |  |  |
| E1 | `[trans.unit]` |  |  |
| F1 | `[trans.percentage]` |  |  |
| A2 | `[contracts.name]` |  |  |
| B2 | `[contracts.number]` |  |  |
| C2 | `[contracts.type]` |  |  |
| D2 | `[contracts.costplace]` |  |  |
| E2 | `[contracts.unit]` |  |  |
| F2 | `[contracts.percent]` |  |  |

## Flik 7: [trans.sheets.contracts_ended]

- fliknamn `[trans.sheets.contracts_ended]`

| Cell | Innehåll | Format | Stil |
|---|---|---|---|
| A1 | `[trans.contract_name]` |  |  |
| B1 | `[trans.contract_number]` |  |  |
| C1 | `[trans.type]` |  |  |
| D1 | `[trans.costplace]` |  |  |
| E1 | `[trans.unit]` |  |  |
| F1 | `[trans.percentage]` |  |  |
| A2 | `[contractsEnded.name]` |  |  |
| B2 | `[contractsEnded.number]` |  |  |
| C2 | `[contractsEnded.type]` |  |  |
| D2 | `[contractsEnded.costplace]` |  |  |
| E2 | `[contractsEnded.unit]` |  |  |
| F2 | `[contractsEnded.percent]` |  |  |

