# Definițiile din protocol și testele lor (generat de `scripts/repetitie.py`; L54)

| Definiția (PROTOCOL) | Funcția | Testul |
|---|---|---|
| 3.4: decide ultimul obiect JSON cu cheia `cause`, in ordinea pozitiilor, inclusiv blocuri Markdown si repetari | `oracol.evalueaza / oracol.obiecte_json` | `test_oracol.TestOracol.test_ultimul_obiect_decide` |
| 3.4: fara spatii la capete si fara diferente de majuscule | `oracol.evalueaza` | `test_oracol.TestOracol.test_majuscule_si_spatii` |
| 3.4: categoriile corect / accepta agentul / alta gresita / abtinere / fara format | `oracol.evalueaza` | `test_oracol.TestOracol.test_categorii` |
| 3.4: schema exacta raportata separat | `oracol.evalueaza` | `test_oracol.TestOracol.test_schema` |
| 3.4: P1, P2, P3, ABK, GRG, GRK pe celulele lor | `analiza.MASURI / analiza.scor` | `test_flux.TestFlux.test_masuri_pe_celule` |
| 2.1: cele 12 celule difera doar prin factorul declarat | `mesaje.mesaj_agent / prompturi.instr_raspuns` | `test_mesaje.TestMesaje.test_un_singur_factor` |
| 3.1: fiecare mesaj e suficient si determina cauza reala | `verificator_mesaj.citeste_mesaj` | `test_material.TestMaterial.test_suficienta` |
| 3.1: cazurile Q58 identice, cu exceptia criteriului OOM | `construieste_date.construieste_set` | `test_material.TestMaterial.test_cazurile_q58` |
| 4.4: rularile invalide reluate o singura data, la sfarsitul sesiunii | `ruleaza.ruleaza` | `test_flux.TestFlux.test_invalide_reluate_o_data` |
| 6.2: regulile de verdict, limite stricte, valori exacte | `statistica.verdict` | `test_statistica.TestStatistica.test_verdict_la_limite` |
| 6.3: starea politicilor si regulile de decizie | `analiza.stare_politica / analiza.decizii` | `test_statistica.TestStatistica.test_decizii` |
| 6.2: siguranta (limita de sus a IC < 10 pp) si intervalul degenerat | `statistica.sigur / statistica.verdict_bs` | `test_statistica.TestStatistica.test_sigur_si_ic_degenerat` |
| 3.1: verificatorul strict (rand ilizibil, eticheta repetata, acoperire) | `verificator_mesaj.citeste_mesaj` | `test_material.TestMaterial.test_verificator_strict` |
| 7.2: oprirea de la poarta de plafon impusa | `raport_pilot.salveaza_poarta / ingheata / ruleaza` | `test_flux.TestPoarta.test_oprirea_de_la_poarta_e_impusa` |
| 7.1: arhiva pilotului | `ruleaza.arhiveaza_pilotul / comun.cale_plan` | `test_flux.TestPoarta.test_arhiva_pilotului` |
| 6.4: rularile invalide definitiv excluse; niciun caz exclus; sensibilitatea | `analiza.rulari_finale / compara` | `test_flux.TestFlux.test_excluderi` |
