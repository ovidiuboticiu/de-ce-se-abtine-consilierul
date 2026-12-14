# Promisiunile protocolului (generat de `scripts/repetitie.py`; L35)

| # | Promisiunea | Verificarea |
|---|---|---|
| 1 | Regulile tehnice pentru cod sunt în `standarde/cerinte_cod.md` și se verifică prin teste automate (`teste/`), deci nu se repetă aici. | teste/ (rulate la pasul 0 al repetitiei) |
| 2 | Se reverifică înainte de înghețare (`api.PRETURI_REVERIFICATE`). | ingheata.probleme_inghetare: api.PRETURI_REVERIFICATE |
| 3 | Cea finală se fixează după pilot, la cel puțin dublul celui mai lung răspuns observat (L22), iar `api.LIMITA_FINALA` se trece pe `True`; | ingheata.probleme_inghetare: api.LIMITA_FINALA si limita >= 2 x cel mai lung raspuns |
| 4 | Plafonul rulării principale se fixează peste el (mai jos), deci limita finală de tokeni trebuie să fie cel mult ~500 (maxim absolut ~27 USD, plafon minim 34 USD), ceea ce, după Q58 (~150 de tokeni pe răspuns), lasă dublul cerut de L22. | ingheata si repetitie: plafon >= ruleaza.plafon_minim_principal() (maximul absolut x 1,25) |
| 5 | decizia se consemnează în 12. | decizia autorului, PROTOCOL 12 (limita de tokeni si plafonul, dupa pilot) |
| 6 | Se fixează după pilot, odată cu limita de tokeni; | ingheata.probleme_inghetare: plafonul minim si plafonul maxim de 60 USD |
| 7 | Simularea se reface înainte de înghețare pe planul final (L36); | ingheata.probleme_inghetare: simulare_volum.json = planul final |
| 8 | Istoricul pilotului se verifică și se analizează față de arhivă, chiar dacă după corectura unică textele sau materialul (deci planurile generate) se schimbă; | comun.cale_plan / cale_cazuri (arhiva), verifica.integritate; teste/test_flux TestPoarta.test_arhiva_pilotului |
| 9 | Coloana `verificat` se completează cu „ok” sau „greșit” pe fiecare rând; | raport_pilot.probleme_fisa, apelata de ingheata (L14, L35) |
| 10 | Rezultatul se consemnează în raport. | raport/schelet_raport.md, sectiunea 5.6 (verificata la pasul 3) |
