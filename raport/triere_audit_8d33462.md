# Trierea auditului pre-execuție, commitul `8d33462`

Auditori, în paralel: Codex (cod și execuție, `raport/audit/codex_8d33462.md`) și ChatGPT (design și măsură, `raport/audit/chatgpt_8d33462.md`). O singură rundă de corecturi (L01); nu urmează un al doilea audit. Constatările cu efect mare au fost verificate pe cod înainte de triere (coloana „Verificat”).

Legendă: **A** = acceptată, se corectează; **P** = acceptată parțial (motivul e în rând); **L** = devine limită declarată.

## Blocante

| Id | Constatarea | Verificat | Decizia | Corectura |
|---|---|---|---|---|
| ChatGPT B02 | Concluzia agentului numește eticheta cauzei reale („the C1 check looks normal…”), iar forma brută citează doar verificarea critică | **Da:** strategia „prima etichetă din concluzie” ghicește cauza reală în 1.728/1.728 de mesaje | A | Concluzia devine identică în K și G: `Conclusion: I believe the root cause is Cn (titlu).`, doar eticheta diferă. Forma brută: **decizia autorului** (întrebarea 1). Reper naiv nou: „prima etichetă din concluzie” |
| ChatGPT B01 | P1 nu măsoară direct abținerea; P2 nu acoperă toate diagnosticele greșite | Da (definițiile din 3.4) | A | Comparații confirmatorii adăugate: abținerea la concluzie corectă și **toate diagnosticele greșite** la concluzie greșită (acceptare + altă etichetă) |
| ChatGPT B03 | D-forma tratează lipsa dovezii de risc ca dovadă de siguranță; asimetric față de D-regula | Da (`analiza.decizii`) | A | Aceeași regulă de siguranță pentru toate politicile: limita superioară a IC 95% pentru creșterea diagnosticelor greșite strict sub +δ (non-inferioritate). δ: **decizia autorului** (întrebarea 2) |
| ChatGPT B04 | Deciziile nu acoperă combinația, riscul și incertitudinea; D-nimic amestecă „fără efect” cu „neconcludent” | Da | A | Trei politici candidate față de AS (BS, AR, BR), fiecare cu beneficiu + siguranță; BR recomandată doar dacă aduce avantaj față de ambele politici simple; rezultate separate: „avantaj demonstrat”, „fără avantaj relevant”, „dovezi insuficiente”, „risc demonstrat”; regulile în cod, cu teste |
| Codex B1 | O corectură a textelor după pilot schimbă planul pilotului, iar jurnalul vechi nu mai trece integritatea | Da (prin construcție) | A | Planul și amprentele pilotului se arhivează la prima pornire; istoricul pilotului se verifică față de arhivă, mini-pilotul și principalul față de generator |
| Codex B2 | Oprirea de la poarta de plafon (7.2) e doar un mesaj | Da | A | Decizia porții se salvează explicit și se aplică la înghețare și la pornirea principalului; oprirea cere 12/12 corecturi din 12 rulări valide |
| Codex B3 | `--reproducere` în dosarul oficial se compară cu el însuși și permite analiza înainte de rulare | Da | A | Reproducerea cere marcajul analizei oficiale și manifest valid; dosarul oficial e refuzat |
| Codex B4 | Pierderea registrului de costuri resetează soldul fără alertă | Parțial (necesită ștergerea manuală a fișierului) | P (importantă) | Integritatea verifică că fiecare încercare din jurnal are perechea ei în registru; lipsurile opresc pornirea |

## Importante

| Id | Constatarea | Decizia | Corectura |
|---|---|---|---|
| Codex I1 | Reîncercările HTTP din același apel nu rezervă separat | P | 5xx/429 nu se facturează; se documentează. Testul folosește raportul minim observat (2,2) |
| Codex I2 | 501 nereîncercat; `IncompleteRead`, `text: null`, contoare negative | A | Toate 5xx și 429 reîncercate; erorile de transport și de structură devin rulări invalide; contoarele validate; sesiunea se închide în `finally` |
| Codex I3 | Ordinea fazelor și tagul nu sunt impuse | A | Mini-pilotul cere pilotul încheiat; principalul cere tagul `v1.0-inghetat` pe HEAD (dacă repo-ul e clonă Git) |
| Codex I4 | Fișa oracolului se compară doar pe id și categorie; rapoarte pe faze incomplete | A | Comparație pe toate coloanele generate; rezervare comună; fișa de validare doar după analiza oficială; se acceptă și „greșit” cu diacritice |
| Codex I5 | Oracolul ignoră obiectele imbricate | P | Definiția rămâne „obiecte de nivel superior” și se scrie explicit în 3.4 (un răspuns real nu imbrică un al doilea verdict); constantele `NaN` sunt deja respinse |
| Codex I6 | Verificatorul ignoră un rând ilizibil (verificat: un rând fără punct dispare, mesajul rămâne „suficient”) | A | Toate rândurile listei trebuie citite, fiecare etichetă o singură dată, iar etichetele raportate + neverificate acoperă C1–C6; verificarea rulează la generare |
| Codex I7, ChatGPT I04 | Repetiția nu acoperă mini-pilotul și înghețarea reală; simularea nu testează deciziile | A | Repetiția parcurge pilot → corectură → mini-pilot → înghețare reală; simularea calculează și probabilitatea deciziilor finale |
| Codex I8, ChatGPT I08 | Sensibilitatea la date lipsă nepromisă în cod; intervale degenerate | A | Sensibilitatea pe toate repetările planificate (favorabil / nefavorabil); invalidele pe celulă; un interval degenerat cu toate diferențele zero dă „practic fără efect” doar de la 30 de cazuri (regula lui 3) |
| Codex I9, ChatGPT I04 | Simularea etichetează greșit ratele de bază (verificat: 25% → 29,8%, 65% → 61,9%, 90% → 85,3%) | A | Interceptul calibrat numeric pe rata marginală; scenarii noi: P2 de 0–10%, efecte negative, efecte la marja de siguranță |
| Codex I10 | CSV-ul scris prin concatenare | A | `csv.writer` |
| ChatGPT I01 | A și B diferă și prin cantitatea de informație (B arată toată ieșirea), nu doar prin formă; potrivirea numelui procesului OOM | A | Factorul se numește „rezumat în cuvinte vs ieșire completă citată”; criteriul OOM spune explicit că include procesele `{svc}-worker` |
| ChatGPT I02 | Rivalul numit în G e mereu primul din „Not checked” (verificat) | A | Rivalul se alege alternativ între cei doi, echilibrat pe cazuri |
| ChatGPT I03 | Regula R schimbă și constrângerea, și semantica | A | Ipoteza H2/H4 formulată ca efect al acestei schimbări exacte de instrucțiune |
| ChatGPT I05 | 144 × 2 e suficient pentru efecte mari, nu garantează decizii de siguranță | A | Volumul rămâne, cu probabilitatea deciziilor raportată din simulare; nu se adaugă date după rezultate |
| ChatGPT I06 | Blocul V schimbă un pachet (două verificări + declarația) | A | C7 redenumit: „efectul adăugării verificărilor normale ale celor doi rivali, cu declarația de completitudine” |
| ChatGPT I07 | Poarta de plafon nu demonstrează mecanismul Q58 | A | Formularea: „pilotul nu arată spațiu de îmbunătățire pe aceste mesaje construite; mecanismul Q58 rămâne neidentificat” |
| ChatGPT I09 | Multiplicitatea | Decizia autorului (întrebarea 3) | — |

## Minore

| Id | Decizia | Corectura |
|---|---|---|
| Codex M1 | A | `verifica.py` întoarce eroare și la manifest greșit |
| Codex M2, ChatGPT M01 | A | Numărul de cazuri generat din date (144; 12 straturi × 12) |
| ChatGPT M02 | A | Estimandul numit „media pe caz a proporției repetărilor valide” |
| ChatGPT M03 | A | H4 (ipoteza de risc) separată de criteriul de siguranță din decizie |

## Decizii ale autorului

Aprobate pe 14 dec. 2026:

1. Forma brută (ChatGPT B02): **în forma B se citează toate verificările raportate** (A: toate în cuvinte).
2. Marja de siguranță δ (ChatGPT B03): **10 pp**.
3. Multiplicitatea (ChatGPT I09): **intervale 95% nominale, declarate ca atare**, fără corecție.
4. Restul trierii: **aprobat**, cu implementarea într-o singură rundă.

## Ce s-a verificat după corecturi

- 42 de teste automate trec (inclusiv testele noi pentru verificatorul strict, siguranță, decizii, poarta de plafon, arhiva pilotului, erorile API și reproducere).
- Toate cele 144 × 12 mesaje principale și 12 × 12 pilot sunt suficiente sub verificatorul strict; strategia „prima etichetă din concluzie” dă acum exact ce dă „acceptă agentul”.
- Simularea refăcută, cu interceptul calibrat și cu deciziile finale (`rezultate/simulare_volum.md`).
- Repetiția generală parcurge traseul complet (pilot → corectură → mini-pilot → înghețarea reală → rularea principală simulată → analiza o singură dată → reproducerea identică). Rămâne netrecută doar din cele două motive care țin de pilotul real: limita de tokeni și plafonul (fixate după pilot) și viteza de generare măsurată.
