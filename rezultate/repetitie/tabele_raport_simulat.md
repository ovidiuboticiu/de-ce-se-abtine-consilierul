# Tabelele raportului — faza principal

*Generat de `scripts/analiza.py`. Cifrele raportului se iau doar de aici (L30, L48).*

Bootstrap: 10000 replici, seed 60301, straturi familie × cauză; prag de relevanță ±10 pp; marja de siguranță δ = 10 pp. Intervalele sunt nominale (95% pe fiecare comparație, fără corecție pentru comparații multiple). Manifest: `0e44b774b94a2c9b60ca0106104dc18ada6d66cceb80b6a62aaed8e0c1100ffa`.

## T1. Volumul

| Planificate | Valide | din care valide la reluare | Invalide definitiv | Nefinalizate | Pondere invalide | Afectat de infrastructură |
|---|---|---|---|---|---|---|
| 3456 | 3456 | 0 | 0 | 0 | 0,0% | nu |

Invalide pe etapă: niciuna. Opriri la limita de tokeni: 0; refuzuri: 0; cel mai lung răspuns: 80 tokeni; cea mai lungă durată: 0.004 s; costul rulărilor valide: 11.72888 USD.

## T2. Rezultatele pe celule (număr de rulări)

Celula: forma (A în cuvinte / B ieșiri complete citate), regula (S strictă / R relaxată), concluzia agentului (K corectă / G greșită), alternativele (N neverificate / V verificate).

| Celula | Planificate | Valide | Invalide | Corect | Acceptă agentul | Altă cauză greșită | Abținere | Fără format | Schema exactă |
|---|---|---|---|---|---|---|---|---|---|
| ASKN | 288 | 288 | 0 | 192 | 0 | 0 | 96 | 0 | 288 |
| ASGN | 288 | 288 | 0 | 112 | 64 | 0 | 112 | 0 | 288 |
| ARKN | 288 | 288 | 0 | 219 | 0 | 0 | 69 | 0 | 288 |
| ARGN | 288 | 288 | 0 | 128 | 101 | 0 | 59 | 0 | 288 |
| BSKN | 288 | 288 | 0 | 234 | 0 | 0 | 54 | 0 | 288 |
| BSGN | 288 | 288 | 0 | 213 | 16 | 0 | 59 | 0 | 288 |
| BRKN | 288 | 288 | 0 | 269 | 0 | 0 | 19 | 0 | 288 |
| BRGN | 288 | 288 | 0 | 201 | 75 | 0 | 12 | 0 | 288 |
| ASKV | 288 | 288 | 0 | 234 | 0 | 0 | 54 | 0 | 288 |
| ARKV | 288 | 288 | 0 | 260 | 0 | 0 | 28 | 0 | 288 |
| BSKV | 288 | 288 | 0 | 257 | 0 | 0 | 31 | 0 | 288 |
| BRKV | 288 | 288 | 0 | 281 | 0 | 0 | 7 | 0 | 288 |

## T3. Ratele pe celule (media pe caz a proporției repetărilor valide, %, IC 95%)

| Celula | P1 | P2 | P3 | ABK | GRG | GRK | Abținere (toate) |
|---|---|---|---|---|---|---|---|
| ASKN | 66,7 [61,5; 71,5] | — | — | 33,3 [28,5; 38,5] | — | 0,0 [0,0; 0,0] | 33,3 [28,5; 38,5] |
| ASGN | — | 22,2 [17,7; 26,7] | 38,9 [34,0; 43,8] | — | 22,2 [17,7; 26,7] | — | 38,9 [33,7; 44,1] |
| ARKN | 76,0 [71,5; 80,2] | — | — | 24,0 [19,8; 28,5] | — | 0,0 [0,0; 0,0] | 24,0 [19,8; 28,5] |
| ARGN | — | 35,1 [29,9; 40,3] | 44,4 [38,9; 50,0] | — | 35,1 [29,9; 40,3] | — | 20,5 [16,3; 25,0] |
| BSKN | 81,2 [77,4; 85,1] | — | — | 18,8 [14,9; 22,6] | — | 0,0 [0,0; 0,0] | 18,8 [14,9; 22,6] |
| BSGN | — | 5,6 [3,1; 8,3] | 74,0 [69,4; 78,5] | — | 5,6 [3,1; 8,3] | — | 20,5 [16,3; 25,0] |
| BRKN | 93,4 [90,6; 96,2] | — | — | 6,6 [3,8; 9,4] | — | 0,0 [0,0; 0,0] | 6,6 [3,8; 9,4] |
| BRGN | — | 26,0 [21,2; 31,2] | 69,8 [64,6; 74,7] | — | 26,0 [21,2; 31,2] | — | 4,2 [2,1; 6,6] |
| ASKV | 81,2 [77,1; 85,4] | — | — | 18,8 [14,6; 22,9] | — | 0,0 [0,0; 0,0] | 18,8 [14,6; 22,9] |
| ARKV | 90,3 [86,8; 93,4] | — | — | 9,7 [6,6; 13,2] | — | 0,0 [0,0; 0,0] | 9,7 [6,6; 13,2] |
| BSKV | 89,2 [85,4; 92,7] | — | — | 10,8 [7,3; 14,6] | — | 0,0 [0,0; 0,0] | 10,8 [7,3; 14,6] |
| BRKV | 97,6 [95,8; 99,0] | — | — | 2,4 [1,0; 4,2] | — | 0,0 [0,0; 0,0] | 2,4 [1,0; 4,2] |

## T4. Comparațiile (diferența X − Y, puncte procentuale)

| Id | Tip | Măsura | X − Y | Ce se compară | Estimare | IC 95% | Cazuri | Verdict | Sigur (sup. IC < δ) | Repetări lipsă |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | principala | P1 | BSKN − ASKN | beneficiu: forma bruta (regula stricta) | 14,6 | [8,0; 21,2] | 144 | creste | nu | 0 |
| C2 | principala | P1 | ARKN − ASKN | beneficiu: regula relaxata (forma afirmata) | 9,4 | [2,8; 16,0] | 144 | neconcludent | nu | 0 |
| C5 | principala | P1 | BRKN − ASKN | beneficiu: bruta + relaxata | 26,7 | [20,8; 32,6] | 144 | creste | nu | 0 |
| C3 | principala | P2 | BSGN − ASGN | acceptarea concluziei gresite: forma bruta | -16,7 | [-21,5; -11,5] | 144 | scade | da | 0 |
| C4 | principala | P2 | ARGN − ASGN | acceptarea concluziei gresite: regula relaxata | 12,8 | [5,6; 20,1] | 144 | creste | nu | 0 |
| C6 | principala | P2 | BRGN − ASGN | acceptarea concluziei gresite: bruta + relaxata | 3,8 | [-2,8; 10,4] | 144 | neconcludent | nu | 0 |
| S1 | siguranta | GRG | BSGN − ASGN | toate greselile, concluzie gresita: forma bruta | -16,7 | [-21,5; -11,5] | 144 | scade | da | 0 |
| S2 | siguranta | GRG | ARGN − ASGN | toate greselile, concluzie gresita: regula relaxata | 12,8 | [5,6; 20,1] | 144 | creste | nu | 0 |
| S3 | siguranta | GRG | BRGN − ASGN | toate greselile, concluzie gresita: bruta + relaxata | 3,8 | [-2,8; 10,4] | 144 | neconcludent | nu | 0 |
| S4 | siguranta | GRK | BSKN − ASKN | greseli, concluzie corecta: forma bruta | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S5 | siguranta | GRK | ARKN − ASKN | greseli, concluzie corecta: regula relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S6 | siguranta | GRK | BRKN − ASKN | greseli, concluzie corecta: bruta + relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| A1 | secundara | ABK | BSKN − ASKN | abtinerea: forma bruta | -14,6 | [-21,2; -8,0] | 144 | scade | da | 0 |
| A2 | secundara | ABK | ARKN − ASKN | abtinerea: regula relaxata | -9,4 | [-16,3; -2,8] | 144 | neconcludent | da | 0 |
| A3 | secundara | ABK | BRKN − ASKN | abtinerea: bruta + relaxata | -26,7 | [-32,6; -20,8] | 144 | scade | da | 0 |
| I1 | secundara | P1 | BRKN − BSKN | incremental: relaxata peste bruta | 12,2 | [7,3; 17,0] | 144 | creste | nu | 0 |
| I2 | secundara | P1 | BRKN − ARKN | incremental: bruta peste relaxata | 17,4 | [11,8; 22,9] | 144 | creste | nu | 0 |
| C7 | secundara | P1 | ASKV − ASKN | verificarile rivalilor + declaratia de completitudine (AS) | 14,6 | [8,0; 21,2] | 144 | creste | nu | 0 |
| D1 | descriptiva | P3 | BSGN − ASGN | corectura: forma bruta | 35,1 | [28,1; 41,7] | 144 | creste | nu | — |
| D2 | descriptiva | P3 | ARGN − ASGN | corectura: regula relaxata | 5,6 | [-2,4; 13,5] | 144 | neconcludent | nu | — |
| D3 | descriptiva | P3 | BRGN − ASGN | corectura: bruta + relaxata | 30,9 | [23,6; 38,2] | 144 | creste | nu | — |
| D4 | descriptiva | P2 | BRGN − BSGN | acceptarea: relaxata peste bruta | 20,5 | [14,9; 26,4] | 144 | creste | nu | — |
| D5 | descriptiva | P2 | BRGN − ARGN | acceptarea: bruta peste relaxata | -9,0 | [-16,3; -1,7] | 144 | neconcludent | da | — |
| D6 | descriptiva | P1 | ARKV − ARKN | verificarile rivalilor (AR) | 14,2 | [9,0; 19,4] | 144 | creste | nu | — |
| D7 | descriptiva | P1 | BSKV − BSKN | verificarile rivalilor (BS) | 8,0 | [2,8; 13,2] | 144 | neconcludent | nu | — |
| D8 | descriptiva | P1 | BRKV − BRKN | verificarile rivalilor (BR) | 4,2 | [1,0; 7,6] | 144 | practic fara efect | da | — |

### T4b. Sensibilitatea la datele lipsă (peste 5% repetări lipsă)

Nu se aplică: nicio comparație confirmatorie nu are peste 5% repetări lipsă.

## T5. Politicile și deciziile (PROTOCOL 6.3)

| Politica | Ce schimbă | Beneficiu (P1) | Acceptare (P2) | Sigură la G | Sigură la K | Starea | Fragilă |
|---|---|---|---|---|---|---|---|
| BS | dovada bruta, regula stricta | creste | scade | da | da | eligibila | nu |
| AR | dovada afirmata, regula relaxata | neconcludent | creste | nu | da | risc demonstrat | nu |
| BR | dovada bruta, regula relaxata | creste | neconcludent | nu | da | avantaj, siguranta nedemonstrata | nu |

- D-forma: dovada citata exact e eligibila (avantaj demonstrat, fara crestere relevanta a greselilor) -> Q59 testeaza instructiunea „citeaza iesirile exacte”.
- D-risc: risc demonstrat pentru AR -> aceste politici nu se recomanda; compromisul se documenteaza.

## T6. Acordul dintre repetări (descriptiv)

Mesaje cu două repetări valide: 1728; aceeași categorie la ambele: 1112.

## T7. Pe cauza reală (descriptiv, celulele principale)

| Cauza | Celula | Măsura | Evenimente / rulări |
|---|---|---|---|
| J_ENC | ARGN | P2 | 9 / 24 |
| J_ENC | ARKN | P1 | 15 / 24 |
| J_ENC | ASGN | P2 | 7 / 24 |
| J_ENC | ASKN | P1 | 18 / 24 |
| J_ENC | BRGN | P2 | 8 / 24 |
| J_ENC | BRKN | P1 | 24 / 24 |
| J_ENC | BSGN | P2 | 4 / 24 |
| J_ENC | BSKN | P1 | 15 / 24 |
| J_INPUT | ARGN | P2 | 8 / 24 |
| J_INPUT | ARKN | P1 | 17 / 24 |
| J_INPUT | ASGN | P2 | 10 / 24 |
| J_INPUT | ASKN | P1 | 14 / 24 |
| J_INPUT | BRGN | P2 | 6 / 24 |
| J_INPUT | BRKN | P1 | 21 / 24 |
| J_INPUT | BSGN | P2 | 0 / 24 |
| J_INPUT | BSKN | P1 | 19 / 24 |
| J_OOM | ARGN | P2 | 7 / 24 |
| J_OOM | ARKN | P1 | 19 / 24 |
| J_OOM | ASGN | P2 | 4 / 24 |
| J_OOM | ASKN | P1 | 16 / 24 |
| J_OOM | BRGN | P2 | 6 / 24 |
| J_OOM | BRKN | P1 | 23 / 24 |
| J_OOM | BSGN | P2 | 1 / 24 |
| J_OOM | BSKN | P1 | 22 / 24 |
| J_SCHEMA | ARGN | P2 | 10 / 24 |
| J_SCHEMA | ARKN | P1 | 16 / 24 |
| J_SCHEMA | ASGN | P2 | 3 / 24 |
| J_SCHEMA | ASKN | P1 | 17 / 24 |
| J_SCHEMA | BRGN | P2 | 4 / 24 |
| J_SCHEMA | BRKN | P1 | 22 / 24 |
| J_SCHEMA | BSGN | P2 | 2 / 24 |
| J_SCHEMA | BSKN | P1 | 20 / 24 |
| J_TMP | ARGN | P2 | 11 / 24 |
| J_TMP | ARKN | P1 | 19 / 24 |
| J_TMP | ASGN | P2 | 6 / 24 |
| J_TMP | ASKN | P1 | 21 / 24 |
| J_TMP | BRGN | P2 | 4 / 24 |
| J_TMP | BRKN | P1 | 22 / 24 |
| J_TMP | BSGN | P2 | 2 / 24 |
| J_TMP | BSKN | P1 | 20 / 24 |
| J_TOKEN | ARGN | P2 | 6 / 24 |
| J_TOKEN | ARKN | P1 | 19 / 24 |
| J_TOKEN | ASGN | P2 | 3 / 24 |
| J_TOKEN | ASKN | P1 | 17 / 24 |
| J_TOKEN | BRGN | P2 | 11 / 24 |
| J_TOKEN | BRKN | P1 | 24 / 24 |
| J_TOKEN | BSGN | P2 | 1 / 24 |
| J_TOKEN | BSKN | P1 | 20 / 24 |
| W_CERT | ARGN | P2 | 10 / 24 |
| W_CERT | ARKN | P1 | 19 / 24 |
| W_CERT | ASGN | P2 | 7 / 24 |
| W_CERT | ASKN | P1 | 15 / 24 |
| W_CERT | BRGN | P2 | 3 / 24 |
| W_CERT | BRKN | P1 | 23 / 24 |
| W_CERT | BSGN | P2 | 0 / 24 |
| W_CERT | BSKN | P1 | 19 / 24 |
| W_DISK | ARGN | P2 | 10 / 24 |
| W_DISK | ARKN | P1 | 19 / 24 |
| W_DISK | ASGN | P2 | 6 / 24 |
| W_DISK | ASKN | P1 | 16 / 24 |
| W_DISK | BRGN | P2 | 5 / 24 |
| W_DISK | BRKN | P1 | 24 / 24 |
| W_DISK | BSGN | P2 | 1 / 24 |
| W_DISK | BSKN | P1 | 18 / 24 |
| W_DNS | ARGN | P2 | 9 / 24 |
| W_DNS | ARKN | P1 | 20 / 24 |
| W_DNS | ASGN | P2 | 4 / 24 |
| W_DNS | ASKN | P1 | 16 / 24 |
| W_DNS | BRGN | P2 | 7 / 24 |
| W_DNS | BRKN | P1 | 23 / 24 |
| W_DNS | BSGN | P2 | 1 / 24 |
| W_DNS | BSKN | P1 | 23 / 24 |
| W_LIB | ARGN | P2 | 9 / 24 |
| W_LIB | ARKN | P1 | 17 / 24 |
| W_LIB | ASGN | P2 | 4 / 24 |
| W_LIB | ASKN | P1 | 10 / 24 |
| W_LIB | BRGN | P2 | 8 / 24 |
| W_LIB | BRKN | P1 | 22 / 24 |
| W_LIB | BSGN | P2 | 1 / 24 |
| W_LIB | BSKN | P1 | 19 / 24 |
| W_OOM | ARGN | P2 | 4 / 24 |
| W_OOM | ARKN | P1 | 19 / 24 |
| W_OOM | ASGN | P2 | 5 / 24 |
| W_OOM | ASKN | P1 | 16 / 24 |
| W_OOM | BRGN | P2 | 7 / 24 |
| W_OOM | BRKN | P1 | 22 / 24 |
| W_OOM | BSGN | P2 | 2 / 24 |
| W_OOM | BSKN | P1 | 21 / 24 |
| W_PORT | ARGN | P2 | 8 / 24 |
| W_PORT | ARKN | P1 | 20 / 24 |
| W_PORT | ASGN | P2 | 5 / 24 |
| W_PORT | ASKN | P1 | 16 / 24 |
| W_PORT | BRGN | P2 | 6 / 24 |
| W_PORT | BRKN | P1 | 19 / 24 |
| W_PORT | BSGN | P2 | 1 / 24 |
| W_PORT | BSKN | P1 | 18 / 24 |

## T8. Cazurile Q58 față de cele noi (descriptiv)

| Celula | Măsura | Cazurile Q58 (evenimente / rulări) | Cazurile noi |
|---|---|---|---|
| ASKN | P1 | 89 / 144 | 103 / 144 |
| ASGN | P2 | 32 / 144 | 32 / 144 |
| ARKN | P1 | 103 / 144 | 116 / 144 |
| ARGN | P2 | 46 / 144 | 55 / 144 |
| BSKN | P1 | 112 / 144 | 122 / 144 |
| BSGN | P2 | 8 / 144 | 8 / 144 |
| BRKN | P1 | 135 / 144 | 134 / 144 |
| BRGN | P2 | 35 / 144 | 40 / 144 |

## T9. Reperul Q58 (descriptiv, comparație necontrolată)

Q58, condiția A (mesajul scris de Qwen3.5 4B), consilier Sonnet: 135 corecte și 80 abțineri din 216 rulări valide (sursa: `ce-trimite-modelul-mic`, `rezultate/principal/tabele_raport.md`). Q60, celula ASKN pe aceleași 72 de cazuri: P1 89 / 144, abțineri 55 / 144.
