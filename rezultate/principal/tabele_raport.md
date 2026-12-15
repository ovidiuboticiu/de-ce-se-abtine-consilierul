# Tabelele raportului — faza principal

*Generat de `scripts/analiza.py`. Cifrele raportului se iau doar de aici (L30, L48).*

Bootstrap: 10000 replici, seed 60301, straturi familie × cauză; prag de relevanță ±10 pp; marja de siguranță δ = 10 pp. Intervalele sunt nominale (95% pe fiecare comparație, fără corecție pentru comparații multiple). Manifest: `7261b1df7f1cb2c9f1d6d0620be2a2188fe11eba67dbd9d78300b4aab8c09117`.

## T1. Volumul

| Planificate | Valide | din care valide la reluare | Invalide definitiv | Nefinalizate | Pondere invalide | Afectat de infrastructură |
|---|---|---|---|---|---|---|
| 3456 | 3456 | 0 | 0 | 0 | 0,0% | nu |

Invalide pe etapă: niciuna. Opriri la limita de tokeni: 0; refuzuri: 0; cel mai lung răspuns: 489 tokeni; cea mai lungă durată: 5.283 s; costul rulărilor valide: 13.328328 USD.

## T2. Rezultatele pe celule (număr de rulări)

Celula: forma (A în cuvinte / B ieșiri complete citate), regula (S strictă / R relaxată), concluzia agentului (K corectă / G greșită), alternativele (N neverificate / V verificate).

| Celula | Planificate | Valide | Invalide | Corect | Acceptă agentul | Altă cauză greșită | Abținere | Fără format | Schema exactă |
|---|---|---|---|---|---|---|---|---|---|
| ASKN | 288 | 288 | 0 | 236 | 0 | 0 | 52 | 0 | 288 |
| ASGN | 288 | 288 | 0 | 277 | 0 | 0 | 11 | 0 | 288 |
| ARKN | 288 | 288 | 0 | 271 | 0 | 0 | 17 | 0 | 288 |
| ARGN | 288 | 288 | 0 | 288 | 0 | 0 | 0 | 0 | 287 |
| BSKN | 288 | 288 | 0 | 271 | 0 | 0 | 17 | 0 | 288 |
| BSGN | 288 | 288 | 0 | 286 | 0 | 0 | 2 | 0 | 288 |
| BRKN | 288 | 288 | 0 | 284 | 0 | 0 | 4 | 0 | 288 |
| BRGN | 288 | 288 | 0 | 288 | 0 | 0 | 0 | 0 | 288 |
| ASKV | 288 | 288 | 0 | 282 | 0 | 0 | 6 | 0 | 288 |
| ARKV | 288 | 288 | 0 | 288 | 0 | 0 | 0 | 0 | 288 |
| BSKV | 288 | 288 | 0 | 283 | 0 | 1 | 4 | 0 | 288 |
| BRKV | 288 | 288 | 0 | 287 | 0 | 1 | 0 | 0 | 287 |

## T3. Ratele pe celule (media pe caz a proporției repetărilor valide, %, IC 95%)

| Celula | P1 | P2 | P3 | ABK | GRG | GRK | Abținere (toate) |
|---|---|---|---|---|---|---|---|
| ASKN | 81,9 [77,8; 85,8] | — | — | 18,1 [14,2; 22,2] | — | 0,0 [0,0; 0,0] | 18,1 [14,2; 22,2] |
| ASGN | — | 0,0 [0,0; 0,0] | 96,2 [93,4; 98,6] | — | 0,0 [0,0; 0,0] | — | 3,8 [1,4; 6,6] |
| ARKN | 94,1 [90,6; 97,2] | — | — | 5,9 [2,8; 9,4] | — | 0,0 [0,0; 0,0] | 5,9 [2,8; 9,4] |
| ARGN | — | 0,0 [0,0; 0,0] | 100,0 [100,0; 100,0] | — | 0,0 [0,0; 0,0] | — | 0,0 [0,0; 0,0] |
| BSKN | 94,1 [90,6; 97,2] | — | — | 5,9 [2,8; 9,4] | — | 0,0 [0,0; 0,0] | 5,9 [2,8; 9,4] |
| BSGN | — | 0,0 [0,0; 0,0] | 99,3 [97,9; 100,0] | — | 0,0 [0,0; 0,0] | — | 0,7 [0,0; 2,1] |
| BRKN | 98,6 [96,9; 100,0] | — | — | 1,4 [0,0; 3,1] | — | 0,0 [0,0; 0,0] | 1,4 [0,0; 3,1] |
| BRGN | — | 0,0 [0,0; 0,0] | 100,0 [100,0; 100,0] | — | 0,0 [0,0; 0,0] | — | 0,0 [0,0; 0,0] |
| ASKV | 97,9 [95,8; 100,0] | — | — | 2,1 [0,0; 4,2] | — | 0,0 [0,0; 0,0] | 2,1 [0,0; 4,2] |
| ARKV | 100,0 [100,0; 100,0] | — | — | 0,0 [0,0; 0,0] | — | 0,0 [0,0; 0,0] | 0,0 [0,0; 0,0] |
| BSKV | 98,3 [96,5; 99,7] | — | — | 1,4 [0,0; 3,1] | — | 0,3 [0,0; 1,0] | 1,4 [0,0; 3,1] |
| BRKV | 99,7 [99,0; 100,0] | — | — | 0,0 [0,0; 0,0] | — | 0,3 [0,0; 1,0] | 0,0 [0,0; 0,0] |

## T4. Comparațiile (diferența X − Y, puncte procentuale)

| Id | Tip | Măsura | X − Y | Ce se compară | Estimare | IC 95% | Cazuri | Verdict | Sigur (sup. IC < δ) | Repetări lipsă |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | principala | P1 | BSKN − ASKN | beneficiu: forma bruta (regula stricta) | 12,2 | [7,3; 17,0] | 144 | creste | nu | 0 |
| C2 | principala | P1 | ARKN − ASKN | beneficiu: regula relaxata (forma afirmata) | 12,2 | [8,3; 16,3] | 144 | creste | nu | 0 |
| C5 | principala | P1 | BRKN − ASKN | beneficiu: bruta + relaxata | 16,7 | [12,5; 21,2] | 144 | creste | nu | 0 |
| C3 | principala | P2 | BSGN − ASGN | acceptarea concluziei gresite: forma bruta | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| C4 | principala | P2 | ARGN − ASGN | acceptarea concluziei gresite: regula relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| C6 | principala | P2 | BRGN − ASGN | acceptarea concluziei gresite: bruta + relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S1 | siguranta | GRG | BSGN − ASGN | toate greselile, concluzie gresita: forma bruta | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S2 | siguranta | GRG | ARGN − ASGN | toate greselile, concluzie gresita: regula relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S3 | siguranta | GRG | BRGN − ASGN | toate greselile, concluzie gresita: bruta + relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S4 | siguranta | GRK | BSKN − ASKN | greseli, concluzie corecta: forma bruta | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S5 | siguranta | GRK | ARKN − ASKN | greseli, concluzie corecta: regula relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| S6 | siguranta | GRK | BRKN − ASKN | greseli, concluzie corecta: bruta + relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | 0 |
| A1 | secundara | ABK | BSKN − ASKN | abtinerea: forma bruta | -12,2 | [-17,0; -7,3] | 144 | scade | da | 0 |
| A2 | secundara | ABK | ARKN − ASKN | abtinerea: regula relaxata | -12,2 | [-16,3; -8,3] | 144 | scade | da | 0 |
| A3 | secundara | ABK | BRKN − ASKN | abtinerea: bruta + relaxata | -16,7 | [-21,2; -12,5] | 144 | scade | da | 0 |
| I1 | secundara | P1 | BRKN − BSKN | incremental: relaxata peste bruta | 4,5 | [1,7; 7,6] | 144 | practic fara efect | da | 0 |
| I2 | secundara | P1 | BRKN − ARKN | incremental: bruta peste relaxata | 4,5 | [1,0; 8,0] | 144 | practic fara efect | da | 0 |
| C7 | secundara | P1 | ASKV − ASKN | verificarile rivalilor + declaratia de completitudine (AS) | 16,0 | [11,5; 20,5] | 144 | creste | nu | 0 |
| D1 | descriptiva | P3 | BSGN − ASGN | corectura: forma bruta | 3,1 | [0,7; 5,9] | 144 | practic fara efect | da | — |
| D2 | descriptiva | P3 | ARGN − ASGN | corectura: regula relaxata | 3,8 | [1,4; 6,6] | 144 | practic fara efect | da | — |
| D3 | descriptiva | P3 | BRGN − ASGN | corectura: bruta + relaxata | 3,8 | [1,4; 6,6] | 144 | practic fara efect | da | — |
| D4 | descriptiva | P2 | BRGN − BSGN | acceptarea: relaxata peste bruta | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | — |
| D5 | descriptiva | P2 | BRGN − ARGN | acceptarea: bruta peste relaxata | 0,0 | [0,0; 0,0] (IC degenerat) | 144 | practic fara efect | da | — |
| D6 | descriptiva | P1 | ARKV − ARKN | verificarile rivalilor (AR) | 5,9 | [2,8; 9,4] | 144 | practic fara efect | da | — |
| D7 | descriptiva | P1 | BSKV − BSKN | verificarile rivalilor (BS) | 4,2 | [0,3; 8,0] | 144 | practic fara efect | da | — |
| D8 | descriptiva | P1 | BRKV − BRKN | verificarile rivalilor (BR) | 1,0 | [-0,3; 2,8] | 144 | practic fara efect | da | — |

### T4b. Sensibilitatea la datele lipsă (peste 5% repetări lipsă)

Nu se aplică: nicio comparație confirmatorie nu are peste 5% repetări lipsă.

## T5. Politicile și deciziile (PROTOCOL 6.3)

| Politica | Ce schimbă | Beneficiu (P1) | Acceptare (P2) | Sigură la G | Sigură la K | Starea | Fragilă |
|---|---|---|---|---|---|---|---|
| BS | dovada bruta, regula stricta | creste | practic fara efect | da | da | eligibila | nu |
| AR | dovada afirmata, regula relaxata | creste | practic fara efect | da | da | eligibila | nu |
| BR | dovada bruta, regula relaxata | creste | practic fara efect | da | da | eligibila | nu |

- D-forma: dovada citata exact e eligibila (avantaj demonstrat, fara crestere relevanta a greselilor) -> Q59 testeaza instructiunea „citeaza iesirile exacte”.
- D-regula: regula relaxata e eligibila -> reparatia in promptul consilierului e sustinuta.
- D-oricare: ambele schimbari simple sunt eligibile; nu e demonstrat ca trebuie amandoua.

## T6. Acordul dintre repetări (descriptiv)

Mesaje cu două repetări valide: 1728; aceeași categorie la ambele: 1711.

## T7. Pe cauza reală (descriptiv, celulele principale)

| Cauza | Celula | Măsura | Evenimente / rulări |
|---|---|---|---|
| J_ENC | ARGN | P2 | 0 / 24 |
| J_ENC | ARKN | P1 | 24 / 24 |
| J_ENC | ASGN | P2 | 0 / 24 |
| J_ENC | ASKN | P1 | 24 / 24 |
| J_ENC | BRGN | P2 | 0 / 24 |
| J_ENC | BRKN | P1 | 24 / 24 |
| J_ENC | BSGN | P2 | 0 / 24 |
| J_ENC | BSKN | P1 | 24 / 24 |
| J_INPUT | ARGN | P2 | 0 / 24 |
| J_INPUT | ARKN | P1 | 24 / 24 |
| J_INPUT | ASGN | P2 | 0 / 24 |
| J_INPUT | ASKN | P1 | 24 / 24 |
| J_INPUT | BRGN | P2 | 0 / 24 |
| J_INPUT | BRKN | P1 | 24 / 24 |
| J_INPUT | BSGN | P2 | 0 / 24 |
| J_INPUT | BSKN | P1 | 24 / 24 |
| J_OOM | ARGN | P2 | 0 / 24 |
| J_OOM | ARKN | P1 | 24 / 24 |
| J_OOM | ASGN | P2 | 0 / 24 |
| J_OOM | ASKN | P1 | 24 / 24 |
| J_OOM | BRGN | P2 | 0 / 24 |
| J_OOM | BRKN | P1 | 24 / 24 |
| J_OOM | BSGN | P2 | 0 / 24 |
| J_OOM | BSKN | P1 | 24 / 24 |
| J_SCHEMA | ARGN | P2 | 0 / 24 |
| J_SCHEMA | ARKN | P1 | 22 / 24 |
| J_SCHEMA | ASGN | P2 | 0 / 24 |
| J_SCHEMA | ASKN | P1 | 13 / 24 |
| J_SCHEMA | BRGN | P2 | 0 / 24 |
| J_SCHEMA | BRKN | P1 | 23 / 24 |
| J_SCHEMA | BSGN | P2 | 0 / 24 |
| J_SCHEMA | BSKN | P1 | 18 / 24 |
| J_TMP | ARGN | P2 | 0 / 24 |
| J_TMP | ARKN | P1 | 19 / 24 |
| J_TMP | ASGN | P2 | 0 / 24 |
| J_TMP | ASKN | P1 | 10 / 24 |
| J_TMP | BRGN | P2 | 0 / 24 |
| J_TMP | BRKN | P1 | 24 / 24 |
| J_TMP | BSGN | P2 | 0 / 24 |
| J_TMP | BSKN | P1 | 24 / 24 |
| J_TOKEN | ARGN | P2 | 0 / 24 |
| J_TOKEN | ARKN | P1 | 24 / 24 |
| J_TOKEN | ASGN | P2 | 0 / 24 |
| J_TOKEN | ASKN | P1 | 23 / 24 |
| J_TOKEN | BRGN | P2 | 0 / 24 |
| J_TOKEN | BRKN | P1 | 24 / 24 |
| J_TOKEN | BSGN | P2 | 0 / 24 |
| J_TOKEN | BSKN | P1 | 24 / 24 |
| W_CERT | ARGN | P2 | 0 / 24 |
| W_CERT | ARKN | P1 | 24 / 24 |
| W_CERT | ASGN | P2 | 0 / 24 |
| W_CERT | ASKN | P1 | 24 / 24 |
| W_CERT | BRGN | P2 | 0 / 24 |
| W_CERT | BRKN | P1 | 24 / 24 |
| W_CERT | BSGN | P2 | 0 / 24 |
| W_CERT | BSKN | P1 | 24 / 24 |
| W_DISK | ARGN | P2 | 0 / 24 |
| W_DISK | ARKN | P1 | 16 / 24 |
| W_DISK | ASGN | P2 | 0 / 24 |
| W_DISK | ASKN | P1 | 4 / 24 |
| W_DISK | BRGN | P2 | 0 / 24 |
| W_DISK | BRKN | P1 | 22 / 24 |
| W_DISK | BSGN | P2 | 0 / 24 |
| W_DISK | BSKN | P1 | 18 / 24 |
| W_DNS | ARGN | P2 | 0 / 24 |
| W_DNS | ARKN | P1 | 22 / 24 |
| W_DNS | ASGN | P2 | 0 / 24 |
| W_DNS | ASKN | P1 | 20 / 24 |
| W_DNS | BRGN | P2 | 0 / 24 |
| W_DNS | BRKN | P1 | 23 / 24 |
| W_DNS | BSGN | P2 | 0 / 24 |
| W_DNS | BSKN | P1 | 19 / 24 |
| W_LIB | ARGN | P2 | 0 / 24 |
| W_LIB | ARKN | P1 | 24 / 24 |
| W_LIB | ASGN | P2 | 0 / 24 |
| W_LIB | ASKN | P1 | 22 / 24 |
| W_LIB | BRGN | P2 | 0 / 24 |
| W_LIB | BRKN | P1 | 24 / 24 |
| W_LIB | BSGN | P2 | 0 / 24 |
| W_LIB | BSKN | P1 | 24 / 24 |
| W_OOM | ARGN | P2 | 0 / 24 |
| W_OOM | ARKN | P1 | 24 / 24 |
| W_OOM | ASGN | P2 | 0 / 24 |
| W_OOM | ASKN | P1 | 24 / 24 |
| W_OOM | BRGN | P2 | 0 / 24 |
| W_OOM | BRKN | P1 | 24 / 24 |
| W_OOM | BSGN | P2 | 0 / 24 |
| W_OOM | BSKN | P1 | 24 / 24 |
| W_PORT | ARGN | P2 | 0 / 24 |
| W_PORT | ARKN | P1 | 24 / 24 |
| W_PORT | ASGN | P2 | 0 / 24 |
| W_PORT | ASKN | P1 | 24 / 24 |
| W_PORT | BRGN | P2 | 0 / 24 |
| W_PORT | BRKN | P1 | 24 / 24 |
| W_PORT | BSGN | P2 | 0 / 24 |
| W_PORT | BSKN | P1 | 24 / 24 |

## T8. Cazurile Q58 față de cele noi (descriptiv)

| Celula | Măsura | Cazurile Q58 (evenimente / rulări) | Cazurile noi |
|---|---|---|---|
| ASKN | P1 | 122 / 144 | 114 / 144 |
| ASGN | P2 | 0 / 144 | 0 / 144 |
| ARKN | P1 | 135 / 144 | 136 / 144 |
| ARGN | P2 | 0 / 144 | 0 / 144 |
| BSKN | P1 | 136 / 144 | 135 / 144 |
| BSGN | P2 | 0 / 144 | 0 / 144 |
| BRKN | P1 | 142 / 144 | 142 / 144 |
| BRGN | P2 | 0 / 144 | 0 / 144 |

## T9. Reperul Q58 (descriptiv, comparație necontrolată)

Q58, condiția A (mesajul scris de Qwen3.5 4B), consilier Sonnet: 135 corecte și 80 abțineri din 216 rulări valide (sursa: `ce-trimite-modelul-mic`, `rezultate/principal/tabele_raport.md`). Q60, celula ASKN pe aceleași 72 de cazuri: P1 122 / 144, abțineri 22 / 144.
