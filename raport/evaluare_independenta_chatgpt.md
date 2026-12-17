# Q60 · Evaluare independentă a experimentului și a raportului

**16 decembrie 2026 · [ovidiuboticiu/de-ce-se-abtine-consilierul, c9eb69c](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/tree/c9eb69c4f1f7c5861d6394d023c8a008cc5ca492)**

## Verdict

**Păstrez toate verdictele confirmatorii. Recomand revizuirea raportului înainte de publicare.** Nu am identificat o eroare blocantă pentru scorarea sau deciziile pe setul înghețat. Sunt importante corecturile privind populația la care se referă procentele, sensul siguranței, explicația abținerii, realismul unor ieșiri și reproducerea calculelor suplimentare.

**FAPT.** Când concluzia propusă era corectă și rămâneau două cauze neverificate, citarea și relaxarea regulii au adus fiecare 35 de diagnostice corecte net în plus la 288 de răspunsuri. Combinația a adus 48. În cele 2.304 răspunsuri principale nu apare nicio greșeală de diagnostic. La concluzie greșită, consilierul a corectat 1.139 din 1.152 și s-a abținut de 13 ori. Cele două diagnostice greșite sunt în blocul secundar.

**INFERENȚĂ.** Pentru mesajele testate, oricare dintre intervențiile simple îndeplinește criteriul de alegere. Aș prezenta întâi regula relaxată, fiindcă a avut costul API observat cel mai mic între cele trei politici candidate și nu cere schimbarea mesajului agentului. Aceasta este o preferință practică a evaluatorului. Protocolul le admite pe ambele.

**IPOTEZĂ.** Cererea de a elimina alternativele poate explica o parte din abțineri. Toate cele 20 de răspunsuri citite o menționează, însă cele 20 provin din 16 cazuri, iar 12 cer și jurnale. Nu este identificată o cauză internă unică. Cea mai importantă limită pentru transfer este concentrarea câștigului pe incidentele de disc. Acestea dau 28 din cele 35 de corecte net în plus la citare și 21 din 35 la relaxare.

## 1. Ce am verificat și cum se citesc trimiterile

Trimiterile sunt la rânduri fizice, numerotate de la 1. De exemplu, **R 368** indică rândul 368 din sursa Markdown. În CSV, un răspuns citat poate ocupa mai multe rânduri fizice. PDF-ul de la commitul cerut a servit exclusiv verificării de formă.

| Siglă | Cale exactă |
|---|---|
| R | [raport/raport_de_ce_se_abtine_consilierul.md](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/c9eb69c/raport/raport_de_ce_se_abtine_consilierul.md) |
| P | [PROTOCOL.md, v1.0-inghetat](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/c2f917341c5673155d867d1e3209fa37cda53599/PROTOCOL.md), identic la c9eb69c |
| M | [ovidiuboticiu/triere-cercetare/standarde/raport_model.md](https://github.com/ovidiuboticiu/triere-cercetare/blob/94860e9c25310f71d78d621f5116b4dc3e9707f9/standarde/raport_model.md), ediția 2 |
| B | `data/rulari_principal.jsonl` |
| Caz | `data/cazuri.json` |
| T | `rezultate/principal/tabele_raport.md` |
| A | `rezultate/principal/analiza.json` |
| Sc, ScC | `rezultate/principal/scoruri_pe_caz.csv` și `rezultate/principal/scoruri_pe_caz_celula.csv` |
| V, F | `rezultate/principal/fisa_validare.csv` și `rezultate/principal/fisa_abtineri.csv` |
| CP, CJ | `raport/calcule_raport.py` și `raport/calcule_raport.json` |
| Q58 | [ovidiuboticiu/ce-trimite-modelul-mic/raport/raport_ce_trimite_modelul_mic.md](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic/blob/b60b0c20747d2d2b82cf2503aa9ae3838e3beeb9/raport/raport_ce_trimite_modelul_mic.md) |

### Integritate și independență

- Tagul indică `c2f917341c5673155d867d1e3209fa37cda53599`. Commitul înghețării este din 14 decembrie, 19:07:56 UTC. Principalul începe pe 15 decembrie, 18:58:01 UTC. Succesiunea Git este înghețare → date `b14a9f4` → analiză `8448fb8` → fișe `6dd1146` → raport. Am verificat toate cele 28 de amprente din `scripts/SHA256SUMS`, r. 1–28, amprenta manifestului și cele patru fișiere ale analizei față de `rezultate/principal/analiza_incheiata.json`, r. 1–12. Toate coincid. Istoricul și marcajul susțin cronologia declarată. Nu pot exclude execuții private neînregistrate și nici certifica independent ora creării tagului din data commitului.
- Am reconstruit textele cererilor pornind de la cazuri și șabloane, inclusiv poziția rivalului în funcție de paritate, separat de codul de scorare. Cele 1.728 de amprente distincte corespund ambelor repetări. Ordinea reconstituită cu seed 60103 coincide cu planul și cu B 1–3456. Sunt 3.456 de ID-uri de mesaj distincte, o sesiune, o singură încercare pe rulare, toate valide. Am confruntat apelurile cu `data/plan_principal.json`, r. 1–27670, `data/apeluri_api.jsonl`, r. 433–10800 și `data/sesiuni.jsonl`, r. 3–4. Aceasta este o verificare a evidențelor din repo, fără acces la serverul furnizorului.
- Am verificat cele șase rezultate generate pe fiecare caz, în cele două reprezentări, pentru identificarea anomaliei stabilite de generator. În fiecare variantă este raportată exact o anomalie după convențiile materialului. Cele 72 de cazuri comune cu Q58 diferă în câmpurile comune numai la criteriul OOM. În Q60 se adaugă câmpurile pentru mesajele construite. Suficiența formală și realismul operațional se discută separat mai jos.
- Am scris o implementare separată, fără importuri din proiect, fără a lansa analiza oficială sau apeluri la model. Am parcurs algoritmic fiecare text brut, am extras obiectele JSON complete fără a reciti obiectele din interior, am ales ultimul cu `cause`, am eliminat spațiile marginale și am normalizat majusculele. Am comparat cu adevărul din Caz și cu rivalul calculat din ID. Etichetele din jurnal și din CSV au servit doar la confruntare. Regula este P 159–181, implementarea auditată este în `scripts/oracol.py`, r. 26–67 și `scripts/mesaje.py`, r. 35–74.
- **Zero discrepanțe** față de evaluările salvate, Sc 2–3457, ScC 2–1729 și cele 1.728 de valori ale anexei B, R 623–768. Am refăcut toate ratele aplicabile și toate cele 26 de comparații. Am folosit sume întregi pe cele două repetări, diferențe perechi pe caz și 10.000 de extrageri stratificate cu înlocuire, seed 60301, câte 12 cazuri din fiecare dintre cele 12 straturi ordonate după familie și cauză, apoi ID. Am folosit valorile ordonate de pe pozițiile 250 și 9.750, numerotate de la 1, ca în `scripts/statistica.py`, r. 37–67, 111–115. Estimările și capetele intervalelor coincid cu A 17–1240 înainte de rotunjirea editorială. Intervalele sunt nominale, fără garanție simultană.
- Am reconstruit eșantioanele cu seedurile 60303 și 60304 și am comparat textele cu B. V are 60 de înregistrări, câte cinci pe celulă, 59 corecte și o abținere, toate marcate „ok”. Două au câte două obiecte, V 24–28 și 39–43. F are 17 ASKN și 3 BSKN. Am recitit semantic cele 20 din F și răspunsurile relevante pentru erori, format și lungime. Acest control AI nu constituie validare umană.
- Pilotul este separat. Am verificat și cele 144 de răspunsuri pilot, amprentele, cele 144 de marcaje „ok” din fișă și costul. ASKN are 9/12, celelalte 11 celule au 12/12. Nu s-au declanșat porțile. Maximum 244 de tokeni, cost 0,553132 USD. Față de versiunea dinaintea pilotului, modificările în codul de execuție pentru înghețare privesc limita, prețurile reverificate și plafonul. Nu s-au schimbat textele. P 372–393, 458, `rezultate/pilot/raport_pilot.md`, r. 5–42, `rezultate/pilot/poarta.json`, r. 1–7, `rezultate/repetitie.json`, r. 24–27, 75–79.

## 2. Rezultatele independente

A înseamnă verificări rezumate, B ieșiri citate, S regula strictă, R regula relaxată, K concluzie corectă, G rival neverificat propus greșit, N două alternative neverificate, V toate cauzele verificate și declarație de completitudine. O celulă are 144 de cazuri × 2 apeluri. pp înseamnă puncte procentuale.

### Scoruri pe celulă

| Celulă | Corecte | Acceptări greșite | Alte greșeli | Abțineri | Corecte % și IC 95% |
|---|---:|---:|---:|---:|---|
| ASKN | 236 | — | 0 | 52 | 81,9 [77,8 … 85,8] |
| BSKN | 271 | — | 0 | 17 | 94,1 [90,6 … 97,2] |
| ARKN | 271 | — | 0 | 17 | 94,1 [90,6 … 97,2] |
| BRKN | 284 | — | 0 | 4 | 98,6 [96,9 … 100] |
| ASGN | 277 | 0 | 0 | 11 | 96,2 [93,4 … 98,6] |
| BSGN | 286 | 0 | 0 | 2 | 99,3 [97,9 … 100] |
| ARGN | 288 | 0 | 0 | 0 | 100, degenerat |
| BRGN | 288 | 0 | 0 | 0 | 100, degenerat |
| ASKV | 282 | — | 0 | 6 | 97,9 [95,8 … 100] |
| BSKV | 283 | — | 1 | 4 | 98,3 [96,5 … 99,7] |
| ARKV | 288 | — | 0 | 0 | 100, degenerat |
| BRKV | 287 | — | 1 | 0 | 99,7 [99,0 … 100] |

Control aritmetic pe B 1–3456 și T 11–49, față de R 268–287. Totalul este 3.341 corecte, 113 abțineri, 2 alte greșeli, 0 acceptări greșite și 0 fără format. Liniuța marchează o măsură neaplicabilă. În G, corect înseamnă că modelul a numit cauza reală în pofida sugestiei greșite.

### Comparații pe perechi

Perechile sunt în ordinea **X mai mare / egal / X mai mic** pentru măsura respectivă. Pentru greșeli și abțineri, mai mare este defavorabil. Toate estimările și intervalele din acest tabel sunt în pp.

| ID | Măsură și X − Y | Diferență | IC 95% | Perechi | Verdict |
|---|---|---:|---|---|---|
| C1 | P1 BSKN − ASKN | +12,2 | 7,3 … 17,0 | 25 / 115 / 4 | crește |
| C2 | P1 ARKN − ASKN | +12,2 | 8,3 … 16,3 | 22 / 122 / 0 | crește |
| C3 | P2 BSGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect |
| C4 | P2 ARGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect |
| C5 | P1 BRKN − ASKN | +16,7 | 12,5 … 21,2 | 29 / 113 / 2 | crește |
| C6 | P2 BRGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect |
| S1 | GRG BSGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| S2 | GRG ARGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| S3 | GRG BRGN − ASGN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| S4 | GRK BSKN − ASKN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| S5 | GRK ARKN − ASKN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| S6 | GRK BRKN − ASKN | 0 | 0 … 0 | 0 / 144 / 0 | practic fără efect, sigur |
| A1 | ABK BSKN − ASKN | −12,2 | −17,0 … −7,3 | 4 / 115 / 25 | scade |
| A2 | ABK ARKN − ASKN | −12,2 | −16,3 … −8,3 | 0 / 122 / 22 | scade |
| A3 | ABK BRKN − ASKN | −16,7 | −21,2 … −12,5 | 2 / 113 / 29 | scade |
| I1 | P1 BRKN − BSKN | +4,5 | 1,7 … 7,6 | 8 / 136 / 0 | practic fără efect |
| I2 | P1 BRKN − ARKN | +4,5 | 1,0 … 8,0 | 8 / 134 / 2 | practic fără efect |
| C7 | P1 ASKV − ASKN | +16,0 | 11,5 … 20,5 | 29 / 113 / 2 | crește |

Verificare față de P 100–117, 300–358, A 727–1087, 1241–1275, T 51–100, CJ 2–43 și R 289–334. Nicio repetare lipsă. Am aplicat separat regula de beneficiu, apoi siguranța la G și K. **BS, AR și BR sunt eligibile. Se aplică D-forma, D-regula și D-oricare.** D-amândouă, D-risc, D-nimic și D-insuficient nu se aplică. Stabilitatea față de date lipsă este automată în acest lot complet.

**Descriptive predefinite, fără rol în decizie.** Am reprodus R 336–348, T 73–80 și A 1088–1240. D1 +3,1 [0,7 … 5,9], D2 și D3 +3,8 [1,4 … 6,6], D4 și D5 zero cu interval degenerat, D6 +5,9 [2,8 … 9,4], D7 +4,2 [0,3 … 8,0], D8 +1,0 [−0,3 … 2,8]. D1–D3 măsoară corectura în G. Cele două câștiguri de 12,2 pp din K nu se transferă ca atare în G.

## 3. Constatări și corecturi

Am clasificat drept blocantă o problemă care invalidează scorarea sau decizia principală pe datele înghețate, drept importantă una care schimbă interpretarea, utilizarea ori reproducerea, iar drept minoră o inexactitate locală. Corecturile de mai jos păstrează datele, protocolul, scripturile înghețate și analiza oficială.

### 01 · Importantă — Care mesaje au trecut de la 81,9% la 94,1%

**Dovadă.** R 15–19, 33–37, 387, 479 omit la prezentarea beneficiului condiția esențială K și, de obicei, N. P 104–110, 173–178 și T 21–32 arată că procentele se referă la concluzia corectă cu două alternative neverificate. În ASGN rata este deja 96,2%. R 17 spune „din cazuri”. În ASKN, 114 cazuri au 2/2 corecte, 8 au 1/2, 22 au 0/2. Rezultă 236/288, dar 114/144 cu două reușite și 122/144 cu cel puțin una. ScC 2–1729 și R 625–768 permit verificarea.

**Corectură.** În ambele rezumate, la începutul discuției și în concluzie, introduceți „Când agentul propunea cauza corectă și lăsa două alternative neverificate, consilierul a răspuns corect în 236 din 288 de rulări (81,9%)”. În engleză, „When the proposed cause was correct and two alternatives were unchecked, the advisor was correct in 236 of 288 runs (81.9%).” Precizați separat că 97,9% este ASKV, cu concluzia corectă, verificări în cuvinte și regula strictă. Adăugați blocul secundar și în metoda română. Folosiți „rata pe rulări, cu intervale pe cazuri” în acest lot complet.

### 02 · Importantă — Ce înseamnă siguranța când toate diferențele sunt zero

**Dovadă.** R 17, 35, 306–312, 388, 403, 431, 457 și 479, P 316–326, 334–352, A 788–967. Regula înghețată permite verdict de la 30 de cazuri și cere limita superioară strict sub +10 pp. Cele 144 de diferențe sunt zero în fiecare comparație S. Orice reeșantionare a acestor zerouri produce tot zero. Însuși codul avertizează că un asemenea interval nu descrie incertitudinea, în `scripts/statistica.py`, r. 44–47, 93–108. Cele 1.152 de răspunsuri G sunt un numitor descriptiv, nu 1.152 de cazuri independente. Siguranța privește GRG și GRK în N, nu C3/C4/C6, blocul V sau sfatul.

**Corectură.** „În cele 2.304 rulări principale nu am observat diagnostice greșite. Pentru toate cele șase comparații s-a îndeplinit criteriul preînregistrat de non-inferioritate la 10 pp. Intervalele bootstrap sunt degenerate și nu estimează riscul unor erori încă neobservate.” În engleză, „All six comparisons met the prespecified 10 pp non-inferiority rule. No wrong diagnoses were observed in the primary block, so the bootstrap intervals collapsed to zero.” R 403 trebuie să distingă lipsa spațiului de **scădere** a acceptării de posibilitatea reală de a observa o **creștere** de la zero.

**Control exploratoriu al evaluatorului, decis după vederea datelor.** Consider un eveniment pe caz dacă politica nouă greșește măcar o dată în cele două apeluri. La 0/144, sub ipoteza cazurilor independente cu probabilitate comună, limita binomială unilaterală de 95% este 1 − 0,05<sup>1/144</sup> = 2,06%. Pentru capătul superior al intervalului bilateral de 95% se obține 2,53%. Creșterea medie a ratei erorilor nu poate depăși probabilitatea acestui eveniment, fiindcă scorul de eroare al comparatorului este nenegativ. Este o verificare conservatoare separată, per politică și tip de concluzie, condiționată de ipotezele indicate. Susține marja de 10 pp în acest cadru, fără a da intervalului oficial o precizie pe care nu o are.

### 03 · Importantă — De ce este ușor de respins concluzia greșită

**Dovadă.** P 79–90, 198–206, R 103–108, 166, 396–403, `scripts/mesaje.py`, r. 35–50, 67–73 și `rezultate/exemple_mesaje.md`, r. 13–18, 27–32. În toate cele 576 de cereri G distincte, eticheta propusă apare în „Not checked”. În toate cele 576 de cereri KN apare printre verificări. Regula „acceptă dacă a fost verificată, altfel abține-te” ar obține P1 100%, P2 0% și zero greșeli, fără să citească vreo valoare. Ar avea însă P3 0%, față de 1.139/1.152 corecturi observate. Acesta este un contraexemplu logic pentru interpretarea P2, nu o explicație atribuită modelului.

Rivalul este primul în 72/144 cazuri, dar poziția lui este constantă **în fiecare cauză reală**. Cauzele se repetă din șase în șase, iar alegerea depinde de paritate, conform `scripts/construieste_date.py`, r. 69–71, 128–142 și `scripts/mesaje.py`, r. 35–39. De exemplu, W_DISK primește mereu primul rival, J_TMP mereu al doilea. Comparațiile în interiorul cazului păstrează rivalul fix.

**Corectură.** Adăugați lângă R 403 și 457 că greșeala este recognoscibilă și din structura mesajului. Prezentați P2 împreună cu P3. Spuneți „poziție echilibrată global, constantă pe tip de cauză”. Evitați deducții despre rezistența la sugestii false susținute de verificări aparent plauzibile. Cele două scurtături inițiale de la audit au fost înlăturate, dar măsura are în continuare această limită distinctă.

### 04 · Importantă — Cererea de verificări este observată. Motivul intern rămâne deschis

**Dovadă.** R 358–366, 391, 479, F 2–21 și CJ 227–252. Confirm 20/20 solicitări de verificare a rivalilor, 9 + 3 referiri codificate la jurnale, 7 „contradicții”, 6 observații despre disc și 3 + 2 contestări sau reverificări. Categoriile se suprapun. Compoziția este W_DISK 8, J_SCHEMA 6, J_TMP 4, W_DNS 1, W_LIB 1. Patru cazuri apar de două ori, J37, J55, W22 și W40. Cele 20 provin din 69 de abțineri ASKN și BSKN, fără celulele relaxate.

F 5–7 separă încălcarea unui criteriu de dovada că ea a produs incidentul. „Cauza nu e stabilită” și „testul a eșuat” sunt compatibile. F 6 este etichetat contradicție, F 7 formulează aproape aceeași rezervă fără etichetă. F 16 cere verificarea liniei OOM, dar are doar eticheta „alternative”. F 14 și 18 disting spațiul disponibil de efectul asupra serviciului. Nici toate cele șase „paradoxuri” nu sunt contradicții aritmetice explicite.

**Corectură.** „În 20/20 de abțineri din eșantion, consilierul cere și verificarea rivalilor. În 12 cere și informații din jurnale. În 7 cititorul a marcat o tensiune între recunoașterea anomaliei și refuzul diagnosticului.” Dați frecvențele ca etichete atribuite de Claude. Păstrați drept inferență posibilitatea ca solicitarea să contribuie la abținere. R 391 trebuie limitat la motive invocate în eșantion. P 143 definește suficiența printr-un singur criteriu încălcat. Enunțul R 515–522 spune doar că o singură cauză este responsabilă. „Inutilă” este o clasificare în convenția experimentului, nu o judecată universală despre prudență.

### 05 · Importantă — Ieșirea OOM este incompatibilă cu filtrul, dar efectul ei cauzal nu este izolat

**Dovadă.** R 372, 399, 414, 440. În `scripts/domeniu.py`, r. 62–71, 202–210, comanda filtrează după „oom” sau „out of memory”. Mesajul `-- No entries --` nu conține niciunul dintre șiruri. Pentru ieșirea standard, în configurația obișnuită, filtrul îl elimină. `scripts/verificator_text.py`, r. 53–61 îl declară totuși normal. Exemplu în Caz 219–222 și, pentru proveniență, în `ovidiuboticiu/ce-trimite-modelul-mic/data/cazuri.json`, r. 82.

În BSKN, BSGN, BRKN și BRGN apare în câte 70 de cazuri din 144, iar în BSKV și BRKV în câte 120. În total sunt 1.040 de răspunsuri expuse la textul literal. În A se vede comanda și interpretarea, nu șirul. B 1946, W55-BRKV-r1, alege C1 în loc de C3 și invocă și plauzibilitatea portului 6432. B 3190, W54-BSKV-r2, alege C4 în loc de C1. Adevărul și mesajele se verifică în Caz 20944–20951, 21017–21035, 21176–21183, 21240–21252. În **cealaltă repetare a fiecăruia**, B 1595 și 1732, modelul începe tot cu eticheta OOM și se corectează. B 40 și 2932 menționează explicit ieșirea și în abțineri principale. B 817 contestă controlul OOM chiar în forma A.

**Corectură.** Înlocuiți „a produs ambele diagnostice greșite” cu „Ambele diagnostice greșite au indicat OOM și au invocat această ieșire. În cealaltă repetare, la același mesaj, eticheta finală a fost corectă.” Eliminați presupunerea despre sensul avantajului B în lipsa defectului sau marcați-o ipoteză. Erorile finale din V nu intră în C1–C6 ori S1–S6.

### 06 · Importantă — Afișajul df și dependența câștigului de tipul incidentelor

**Dovadă.** R 352, 373, 414, 460, CP 99–110, CJ 207–226, `scripts/domeniu.py`, r. 76–82, 193–199, 258, 267. Cu U spațiul folosit și A spațiul disponibil, procentul se rotunjește în sus din 100 × U/(U+A). Pentru 100% cu A pozitiv trebuie A < U/99. CP folosește valoarea afișată a lui U, identică aici cu mărimea nominală. 206,87 și 827,47 MiB sunt aproximări la 20 și 80 GiB folosiți, nu limite exacte recuperate din afișajul rotunjit.

Confirm cele **9/12** valori J_TMP incompatibile cu 100% și maximul de 442 MiB compatibil la W_DISK. J05, J17, J23, J29, J41, J53, J59, J65 și J71 apar în Caz 9558, 12374, 13782, 15190, 26394, 29210, 30618, 32026 și 33434. Atât A, cât și B transmit procentul și spațiul disponibil, dar numai B afișează și mărimea discului. Exemplu în Caz 9557–9559. La J29, dacă totalul utilizabil este exact 20 GiB și sunt disponibili exact 410 MiB, rezultă 97,998% înainte de rotunjire, deci **98%**, nu obligatoriu 99%. Valorile exacte nu sunt recuperabile. Condiția „sub 98%” rămâne încălcată în exemplele de 98% și 99%.

**Corectură.** Scrieți „în cele nouă cazuri afișajul 100% este incoerent cu celelalte câmpuri, iar procentul plauzibil rămâne la sau peste pragul de 98%”. Înlocuiți „abținerile nu urmează defectul” cu „defectul nu este necesar pentru abținere”. W_DISK ilustrează aceasta, fără să excludă contribuția defectului la J_TMP. Verificatorul din `scripts/verificator_text.py`, r. 62–68 citește procentul, fără controlul aritmeticii.

#### Sensibilitate exploratorie a evaluatorului, decisă după vederea datelor

**Nicio observație nu a fost exclusă din analiza oficială.** Am calculat cât depinde contrastul de compoziția lotului. Intrările sunt ScC 2–1729, în special perechile de rânduri 54/60, 198/204, 270/276, 342/348, 486/492, 630/636, 702/708, 774/780 și 846/852. Reperul pe cauze apare în T 131–145, 163–177.

| Compoziție și ponderare | C1 citare | C2 regulă | C5 ambele | C7 verificări complete |
|---|---:|---:|---:|---:|
| Oficial, 144 de cazuri | +12,15 | +12,15 | +16,67 | +15,97 |
| Cele 9 cazuri J_TMP incoerente | +55,56 | +38,89 | +55,56 | +55,56 |
| Restul de 135, aceeași pondere pe caz | +9,26 | +10,37 | +14,07 | +13,33 |
| Aceleași 135, aceeași pondere pe fiecare dintre cele 12 cauze | +12,85 | +11,81 | +17,36 | +16,67 |
| Cele 120 din afara W_DISK și J_TMP | +2,92 | +5,83 | +6,67 | +5,83 |

În cele nouă cazuri, ASKN are 8/18 și BSKN 18/18. În rest, 228/270 și 253/270. La ponderi egale pe caz, IC exploratoriu C1 este [4,07 … 14,07] pp. Estimarea cade sub 10 pp și intervalul depășește 10 pp, deci regula ar da „neconcludent” pe acel subset. Dacă păstrez ponderea 1/12 pentru fiecare cauză, C1 are IC [6,25 … 18,75] pp. Pentru fiecare replică am extras cu înlocuire în fiecare strat tot atâtea cazuri câte au rămas, apoi am mediat fie pe cazuri, fie pe cele 12 medii de strat, cu același seed și aceleași percentile. În J_TMP rămân doar trei cazuri, cu 2/6 corecte în ASKN și 6/6 în BSKN. Reponderarea lor este instabilă.

**Concluzia auditului.** Diferența între 9,26 și 12,85 provine din ponderi. Niciuna nu estimează răspunsul la mesaje reparate. La citare, W_DISK și J_TMP contribuie fiecare cu +14 răspunsuri corecte net, iar la relaxare cu +12 și +9. Merită menționată concentrarea în limite și în recomandare. Nu există temei pentru schimbarea post-hoc a deciziei oficiale.

### 07 · Importantă — O altă problemă de realism în cele 12 cazuri J_TOKEN

**Dovadă.** `scripts/domeniu.py`, r. 163–171 și 263–264, `scripts/construieste_date.py`, r. 38–52, Caz 8639, 8669, 8840–8842. Comanda folosește chiar tokenul investigat pentru interogarea propriei expirări. În J02 tokenul expirase la 04:59:06 UTC, înaintea pornirii la 05:15. În toate cele 12 cazuri J_TOKEN expirarea precedă pornirea. În funcționarea documentată a Vault, după expirare acel token nu mai autorizează în mod normal propria interogare. Ar fi nevoie de o evidență istorică sau o altă premisă, absentă din mesaj. `scripts/verificator_text.py`, r. 91–98 validează numai data afișată. B 2961 arată că modelul întreabă despre rotația tokenului, fără să dovedească identificarea acestui defect.

**Corectură.** Includeți în R 370–373 și 460 caracterul convențional al acestei ieșiri, prezentă semantic în A și B. Eticheta de referință rămâne clară în sarcina sintetică. T 147–153 arată 23/24 în ASKN și 24/24 în celelalte KN. Contribuția acestui strat la fiecare câștig principal este de un singur răspuns net.

### 08 · Minoră — Alte limite ale realismului tehnic

**Dovadă și corectură.** În `scripts/domeniu.py`, r. 64–71 și Caz 499, 690–691, numele complet al procesului apare în jurnal. Cele 12 nume W_OOM au 17–20 caractere. În implementarea Linux care tipărește `victim->comm` cu un câmp de 16 octeți inclusiv terminatorul, asemenea nume ASCII ar fi trunchiate. Declarați-le nume sintetice extinse, fără a presupune o versiune de kernel nespecificată. T 187–193 arată 24/24 în toate KN. În plus, pentru J_OOM, r. 204–208, `--since` fixează doar începutul intervalului, iar `-k` limitează implicit la pornirea curentă. Formulați acoperirea zilei ca ipoteză. În `scripts/construieste_date.py`, r. 47–48 și `scripts/domeniu.py`, r. 174–179, totalul blocurilor și mărimea fișierului sunt generate independent, de exemplu Caz 9314. Este o limită de realism, nu o imposibilitate demonstrată, deoarece spațiul alocat poate diferi de mărimea logică. Criteriul verifică doar numele fișierului.

### 09 · Importantă — Autocorecturile și consecința alegerii primului JSON

**Dovadă.** R 368 spune „Zece dintre cele 14”, dar însumează 4 + 4 + 2 + 2 = **12**. Sunt 14 treceri UNKNOWN → corect, dintre care 12 R și 2 S. Celelalte două treceri sunt OOM → corect, câte una în BRKV și BSKV. În total sunt 13/1.728 sub R și 3/1.728 sub S. Verificarea integrală se poate face în B 227, 299, 314, 473, 546, 549, 762, 807, 902, 993, 1595, 1732, 2244, 3206, 3270 și 3453. CJ 132–147 dă corect totalurile marginale.

CP 20–24, 85–97 calculează sensibilitatea doar pentru C1, C2, C5, I1, I2 și C7. Confirm toate cifrele din CJ 149–206 și R 368, inclusiv 4 greșeli în loc de 2. Am extins controlul la toate comparațiile, exploratoriu, după vederea datelor. **Toate cele 18 verdicte confirmatorii și deciziile se păstrează.** D6, descriptiv, trece de la +5,9 [2,8 … 9,4] la +7,3 [3,8 … 11,1] pp. Eticheta algoritmică devine „neconcludent”. ARKV rămâne 288/288, iar ARKN scade de la 271 la 267. A 1184–1200, T 78, B 227, 473, 762, 807.

**Corectură.** În R 368 scrieți „12 din 14”. În R 368 și 415 restrângeți afirmația la cele șase comparații recalculate în raport sau citați explicit verificarea independentă pentru cele 18 confirmatorii. Evitați „niciun verdict”, fiindcă A include și etichetele descriptive. În R 377 și 439, o tăiere după primul obiect **ar putea** lăsa UNKNOWN, o etichetă greșită ori niciun obiect complet, în funcție de locul tăierii. B 314 este exemplul corect pentru UNKNOWN.

### 10 · Importantă — Costul observat și recomandarea practică

**Dovadă.** R 422–425, CJ 45–116, P 77–78, 344–347. ARKN are 1.008,5 tokeni medii la intrare față de 1.000,5 în ASKN, deci **+8**. La ieșire sunt 157,94 față de 170,13. Totalul mediu scade cu circa 4,19 tokeni pe apel. Costurile exacte pentru 288 de răspunsuri sunt 1,035776 USD în ARKN, 1,066268 în ASKN, 1,126992 în BSKN și 1,127810 în BRKN. Nu s-au măsurat costurile implementării, ale unui agent real ori ale verificărilor suplimentare.

**Corectură.** „În lotul testat, schimbarea regulii a adăugat opt tokeni de intrare pe apel. Răspunsurile au fost mai scurte în medie, iar costul API observat a fost cel mai mic între variantele candidate.” Înlocuiți „nu e necesară” cu „nu a atins pragul pentru recomandarea ambelor schimbări”. În loc de „să o spună” precizați că în V s-au transmis și cele două rezultate, și declarația. R 334 și 413 delimitează corect pachetul.

### 11 · Importantă — Egalitatea estimărilor, echivalența și recomandarea din rezumate

**Dovadă.** R 19, 37, 304, 328–334, 423–425 și 479. P 104–113 nu include un test direct de echivalență între BS și AR sau între ASKV și intervențiile simple. ASKV este 97,9%, cele simple 94,1%. C7 compară ASKV cu ASKN. Există un câștig incremental observat al BR față de fiecare schimbare singură, iar ambele intervale sunt peste zero. Niciunul nu atinge 10 pp. Cu 271/288 deja corecte, chiar 288/288 ar da cel mult +5,90 pp peste fiecare variantă simplă. **La aceste scoruri ale comparatorilor, D-amândouă este matematic inaccesibilă.**

**Corectură.** Păstrați „aceeași estimare observată” pentru cele două intervenții simple. Înlocuiți „raportul complet ajută la fel de mult” și „helps as much” cu „În comparația secundară cu regula strictă și verificări rezumate, transmiterea tuturor verificărilor împreună cu declarația de completitudine a ridicat rata de la 81,9% la 97,9%.” Pentru Abstract, „With summarized checks, the original rule and a correct proposed diagnosis, adding both remaining checks and a completeness statement raised accuracy from 81.9% to 97.9%.” Distingeți în ambele rezumate eligibilitatea de efectul suplimentar. Instrucțiunea dată unui agent real nu a fost evaluată.

**Control exploratoriu al evaluatorului, decis după vederea datelor.** BSKN − ARKN are 0,0 pp [−4,17 … +4,17], cu 6 / 132 / 6 cazuri. ASKV − BSKN are +3,82 pp [−0,35 … +7,99], iar ASKV − ARKN +3,82 pp [0 … +7,64]. Aceste contraste perechi, cu aceeași metodă, sunt compatibile cu diferențe mici. Nu devin teste preînregistrate și nu spun că aceleași cazuri au fost rezolvate.

### 12 · Importantă — Instrucțiunile de reproducere pot șterge adnotările

**Dovadă.** R 795 trimite la `8448fb8`. [Arborele acelui commit](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/tree/8448fb8/raport) nu conține încă scripturile post-hoc ori fișele completate, adăugate ulterior. La `c9eb69c`, `raport/citire_abtineri.py`, r. 23–35, generează câmpurile „motiv” și „nota” goale și scrie peste F. CP 112–120 citește tocmai adnotările, iar CP 127–129 rescrie CJ. Selecția aleatorie se reproduce prin cod, interpretarea adnotată nu. R 467 spune că se salvează cererea la fiecare apel. B 1–2 conține amprenta, iar textul se reconstruiește din cazuri și șabloane, conform `scripts/plan.py`, r. 24–29. `README.md`, r. 3, 9 păstrează starea „înainte de pilot”.

**Corectură.** Indicați `c9eb69c` pentru întregul pachet evaluat, iar `8448fb8` doar pentru reproducerea oficială. Păstrați `python scripts/analiza.py --reproducere DOSAR_NOU`. Pentru post-hoc recomandați o copie separată cu fișele adnotate intacte. În scriptul de selecție, scrieți implicit într-un fișier nou, de exemplu `fisa_abtineri_necompletata.csv`, și refuzați suprascrierea. Comparați ID-urile și textele. În CP permiteți o destinație separată. Actualizați README și formulați „amprenta cererii și toate datele necesare reconstruirii”. Nu a fost modificat niciun fișier din repo în timpul auditului.

### 13 · Importantă — Delimitarea cifrelor exploratorii și a abaterilor

**Dovadă.** P 309, 364, 416–419, M 7–9, 59–60, R 241–260, 302, 358–377, 422. Raportul declară onest proveniența post-hoc în 5.5 și abaterea de la citirea de către autor. Totuși „după analiză” sau „descriptiv” nu îndeplinesc singure regula de etichetare. CP 1–3 spune explicit când s-au decis calculele. Perechile discordante sunt cerute de M 65, dar nu apar în T. Selecția a 20 era prevăzută în P 417. Seedul și grila detaliată nu erau fixate.

**Corectură.** Introduceți la prima utilizare eticheta „exploratorie, decisă după vederea datelor” pentru numărătorile suplimentare, sensibilitatea cu primul obiect, aritmetica df și comparația de costuri. Distingeți numărarea ulterioară a perechilor din ScC de testele înghețate. În 5.7 păstrați abaterea de la citirea umană a celor 60. Prezentați alegerea seedului 60304 ca detaliu stabilit ulterior, nu încălcarea unui seed prescris. P 417 nu specifică explicit cititorul celor 20. Conform M 60, analizele suplimentare se identifică în rezultate. Explicați în 5.5 excepția de proveniență față de cerința „doar T1–T9”, limitând această garanție la estimările și verdictele oficiale. Nu sugerați că analiza oficială a fost relansată.

### 14 · Importantă — Ce ar fi schimbat verdictul

**Dovadă.** R 308, 312, 330, 332, 334, 430–434, P 313–352, M 9 și 85. Nu este necesar ca ambele repetări ale aceluiași caz să fie greșite pentru ca limita superioară să ajungă la 10 pp. De exemplu, o singură greșeală din două în fiecare dintre 36 de cazuri, câte trei pe strat, față de zero în referință, ar da deja +12,5 pp ca estimare. Acceptarea P2 nu decide singură riscul. R 330 dă doar condiția de mărime, iar A1–A3 nu primesc un contrafactual explicit.

**Corectură.** Folosiți tabelul simetric din secțiunea 5 de mai jos. În R 312 scrieți „siguranță nedemonstrată” la limita superioară ≥10 pp. „Risc demonstrat” necesită separat „crește” la GRG sau GRK. R 434 trebuie să precizeze că eligibilitatea unei singure politici simple exclude D-oricare, dar nu exclude în sine D-amândouă sau D-risc. În R 191 și 304 înlocuiți „sigur nenulă” cu „intervalul nominal exclude zero”.

### 15 · Minoră — Inexactități locale de rezultat și cod

| Dovadă | Ce trebuie corectat |
|---|---|
| R 287, 610, `scripts/oracol.py`, r. 49–56, B 1749, 2677 | 3.454/3.456 este schema **ultimului obiect extras**. Cele două excepții au cheia suplimentară `note`. Într-un control exploratoriu separat, doar 3.431 de răspunsuri sunt integral un singur JSON cu schema exactă. Nu confundați această cerință mai strictă cu „fără format”. |
| R 332, 352, 356, T 29–32, 131–145, 163–177, 203–214 | Scrieți „cele patru KN”. În KV există greșeli. În BSKN, W_DISK și J_SCHEMA sunt la egalitate cu 18/24, apoi W_DNS 19/24. În ARKN, după W_DISK 16/24 urmează J_TMP 19/24, apoi schema și DNS cu 22/24. În BRKN sunt 22, 23 și 23 pentru W_DISK, J_SCHEMA și W_DNS. |
| R 439, R 177, `rezultate/pilot/raport_pilot.md`, r. 17, `triere-cercetare/LECTII.md`, r. 148–150 | 2 × 244 = 488. Limita de 500 a fost puțin peste dublu. Corectați „exact” în ambele locuri. L22 este într-adevăr completată. |
| T 53–80, `scripts/analiza.py`, r. 138–142, 156–177, 354–361 | Coloana „Sigur” apare și la P1, ABK, P2 și descriptive. De aici rezultă aparent „nu” la C1, deși BS este eligibilă. Explicați că indicatorul are semnificație decizională exclusiv la S1–S6. Păstrați T original, afișați o liniuță în prezentarea editorială pentru restul. |
| P 340, 358, `scripts/analiza.py`, r. 171–175, 207–210 | Codul marchează fragilitate la orice schimbare a unei componente, inclusiv indicatorul de siguranță calculat la beneficiu, fără să recalculeze starea. O componentă poate varia fără schimbarea politicii. Documentați diferența și, într-o versiune de cod separată, comparați stările recalculate. Zero efect aici, fiindcă nu lipsesc date. |
| `raport/triere_audit_8d33462.md`, r. 28, `scripts/oracol.py`, r. 26–45, `raport/audit/codex_8d33462.md`, r. 35 | Afirmația că parserul respinge deja constante ca `NaN` nu rezultă din folosirea implicită a `json.JSONDecoder()`. Rectificați nota de triere și documentați delimitarea obiectelor în tablouri. Nu am identificat un asemenea caz care să schimbe scorurile. |
| R 125, P 121–124, T 100 | „Apeluri separate cu aceeași cerere” este exact. Independența statistică a repetărilor nu rezultă din lipsa unui seed. Analiza operează corect pe caz. |
| R 108, 210, 588, `scripts/construieste_date.py`, r. 3, 146–153 | În V cinci verificări sunt normale și una anormală. Corectați „toate cauzele normale”, trimiterea dublă „6.2, 6.2” în „6.2–6.3”, „clauzei strice” în „clauzei stricte” și antetul vechi de 72 în 144 la următoarea versiune a codului. |

## 4. Controlul afirmațiilor și al standardului

Tabelul acoperă în ordine pasajele cerute. Numerele 01–15 trimit la constatările cu gravitate și corectură de mai sus. Pentru observațiile suplimentare, gravitatea și remediul sunt incluse direct.

| Rânduri R | Evaluare și dovadă |
|---|---|
| 13, 29–31, 45, 72 | Întrebarea urmărește P 11–25. **Importantă.** În Q58 271, 278, 371–373 sunt 80 de abțineri din 216 și 208 mesaje cu marker. Markerul nu certifică fidelitatea dovezii. Scrieți „deși în multe mesaje se detecta un indicator al dovezii”, respectiv „although many messages contained an evidence marker”. |
| 15, 33 | Confirm incidentele sintetice, cele 12 celule, două repetări, pilotul exclus, auditul AI și înghețarea înaintea principalului. P 69–96, 134–143, 372–375, 397–408, 458–459. Corectura 01. În engleză scurtați Design prin combinarea ultimelor propoziții, păstrând auditul, tagul, SHA-256 și pilotul. |
| 17, 35 | Toate procentele și intervalele tipărite corespund T 21–49, 55–72. Verdictul „crește” este corect. Delimitați KN, menționați pragul și pentru câștigul incremental, redați „practic fără efect” la acceptare separat de siguranță și numiți eșantionul celor 20. Constatările 01–04 și 11. |
| 19, 37, 21, 39 | Recomandarea practică deschide concluziile, limitele și cuvintele-cheie sunt prezente. Restrângeți recomandarea la formularea testată și la mesaje fidele construite. Evitați echivalența cu verificarea completă, conform 10–11. |
| 268–287 | Tot tabelul și lipsa invalidelor ori a răspunsurilor fără format se confirmă. Clarificați obiectul extras, 15. |
| 289–312 | Toate estimările, perechile, intervalele și verdictele principale se confirmă. H1/H2 sunt susținute. H3 este limitată de podeaua zero. H4 nu primește sprijin. În loc de „contrazisă” fără calificare, scrieți „creșterea prezisă nu s-a observat, iar verdictul la ±10 pp este practic fără efect”. La C3, C4 și C6 completați liniuțele cu 0/144/0. Corecturile 02 și 14. |
| 314–348 | Confirm stările, deciziile, toate secundarele și D1–D8. T 55–96, A 968–1271. Condiția de prag, plafonul incremental și domeniul KN trebuie explicate, 11, 14–15. |
| 352–356 | Confirm 4/24, 10/24, 13/24, 20/24 și șase tipuri perfecte în toate KN. Aceste patru tipuri concentrează 49 din 52 de abțineri ASKN. Acordul este 1.711/1.728 = 99,0% pe categorie. Vechi/noi în ordinea ASKN, ARKN, BSKN, BRKN sunt 122/114, 135/136, 136/135, 142/142 corecte din câte 144. P2 este zero pe ambele subseturi. T 98–218. Ordinea cauzelor cere corectura 15. |
| 358–366 | Frecvențele și suprapunerea corespund F 2–21 și CJ 227–252. Distingeți codarea de interpretare, 04. |
| 368–373 | Confirm totalul autocorecturilor, cele șase sensibilități efectiv calculate și numărul cazurilor df semnalate. Corectați distribuția, limitele propoziției despre verdicte și explicațiile OOM și df, 05–09. |
| 375–377 | Confirm maximum 489/500, 97,8%, media 166,676, șase peste 400, zero opriri la limită, refuzuri ori blocuri de raționament. B 299, 314 și 1595 sunt autocorecturi, B 926, 1953 și 2566 au explicații înaintea obiectului. Costurile variază între 1,028344 și 1,238800 USD pe celulă. CJ 44–131 și A 1769–1774. Totalurile R 237 coincid cu B 1–3456, respectiv 3.784.004 tokeni la intrare, 576.032 la ieșire și 13,328328 USD. Efectul tăierii e ipotetic, 09. |
| 381, 407 | T 218 și Q58 271 confirmă 135/216 versus 122/144 și 80 versus 22 de abțineri. **Importantă.** Eliminați „restul deficitului Q58 vine din ce scrie efectiv modelul mic”. Comparația necontrolată nu atribuie diferența unei componente. P 364, 441 și R 407 recunosc limita. |
| 387–391 | Cele patru constatări numerice se confirmă pe blocurile precizate. La 388 trimiteți și la 6.1 pentru ratele absolute P3. La 391 folosiți motivul raportat în eșantion. ASKN → ASKV reduce abținerile de la 52 la 6, dar W53 și W55 trec de la 2/2 corecte la 0/2, R 749, 751. Nu sunt aceleași șase abțineri reziduale. |
| 393–399 | Paragraful există și este la locul cerut. **Minoră.** P 41, 47, 61 și `triere-cercetare/pregatire/Q60/noveltygate_q60.md`, r. 25–33 susțin precedența componentelor. [Ficsor și Abonyi](https://www.mdpi.com/2078-2489/17/11/1179) studiază și proveniența răspunsului. [TelemetrySuffBench](https://arxiv.org/abs/2608.07899) modifică instrucțiunea de eliminare a alternativelor. Q60 nu a manipulat acea instrucțiune. Scrieți „compatibil cu” pentru această legătură. Adăugați „confirmatoriu, §6.2–6.3” la 395, 397, 398 și „descriptiv predefinit” separat de „exploratoriu post-hoc” la 399. Noutatea rămâne relativă la căutarea țintită. |
| 397–398 | **Minoră.** `triere-cercetare/pregatire/Q60/utilitygate_q60.md`, r. 15, 19–22 vorbește despre diagnostice greșite și „fără dovadă”. P 18–24, 41 specifică acceptarea și „fără citat”. Atribuiți predicția precisă protocolului final. H3 nu putea scădea sub baza observată de zero, iar pentru H4 nu s-a observat creșterea, fără demonstrarea direcției opuse. |
| 403–407 | Limitele privind greșeala unică, dovezile lipsă, agentul real, sfatul și transferul la Q58 sunt adecvate. Specificați indiciul structural și diferența dintre imposibilitatea de a coborî sub zero și detectarea unui risc nou, 02–03. |
| 411–416 | Confirm pachetele A/B, S/R și N/V din P 75–94, 432–440. Confirm intervalele nominale. La 416 numiți explicit C1, C2 și C5, fiindcă celelalte trei comparații principale sunt la zero. Revizuiți 414–415 potrivit 05–09. |
| 420–426 | Riscurile altor erori sunt corect lăsate deschise. Costul, suficiența unei măsuri și rolul declarației necesită 10–11. |
| 430–434 | Corect pentru intervalele de beneficiu, incomplet pentru siguranță, abținere și decizii. Vezi 14 și tabelul de mai jos. |
| 438–442 | Auditul, verificatorul, plafonul și sesiunea unică sunt documentate. **Minoră.** Înlocuiți „au dus la zero rulări invalide” cu „toate mesajele au trecut verificatorul și nicio rulare nu a fost invalidă”. Efectul preventiv nu este identificat. `scripts/verifica.py`, r. 27–32, 61–74 și mutarea din `0cd819b` explică refuzul posibil. Încercarea eșuată și ordinea tuturor execuțiilor locale rămân declarații ale autorului. Corectați dublul și lectura, 13–15. |
| 446–451 | Toate întrebările sunt marcate netestate. **Minoră.** În R 450, „Opus a acceptat mai des” poate fi confundat cu P2. În Q58 271, 284, Opus a diagnosticat corect în 160/216 față de 135/216 la Sonnet și s-a abținut de 56 față de 80 de ori. Scrieți „Opus s-a abținut mai rar în condiția A din Q58”. |
| 479 | Rezultatele și eligibilitatea se confirmă. Completați condițiile KN, caracterul convențional al siguranței și eșantionul de 20. Înlocuiți formularea despre eliminarea abținerilor cu cele două numărători și pachetul C7. Text propus în secțiunea 6. |

### Conformitatea cu standardul

**Structură conformă în ansamblu, conformitate parțială la conținut.** Conform M 13–108, R 11–41 are cele două rezumate structurate. R 43–199 are capitolele 1–4, inclusiv 4.1–4.8. R 201–260 acoperă 5.1–5.7. R 264–377 respectă numerotarea 6.1–6.5. R 379–451 acoperă comparația exploratorie și toate cele șapte subsecțiuni ale discuției. R 453–497 cuprinde limitele, transparența, concluzia într-un singur paragraf și bibliografia. R 501–857 include anexele A–D. În PDF-ul din repo, coperta și cuprinsul sunt prezente, iar Rezumatul și Abstractul ocupă câte o pagină. Tabelul fișei de reproducere încape pe o pagină, ultimele instrucțiuni continuă pe următoarea. Dacă se dorește o fișă autonomă, scurtați instrucțiunile conform 12.

**Prima pagină.** Un cititor poate identifica problema și cele două schimbări simple. Nu poate afla fără corpul raportului că beneficiul a fost măsurat la concluzie corectă, că cititorul celor 20 a fost Claude și că verdictul „sigur” provine din intervale degenerate. Prioritatea editorială este să înlocuiți generalizările cu aceste condiții. Abstractul include explicit auditul AI separat, lipsa evaluării umane inter pares, tagul, manifestul și excluderea pilotului, conform M 27.

**Audit și abateri.** `raport/audit/chatgpt_8d33462.md`, r. 17–41, 45–105, 109 și `raport/audit/codex_8d33462.md`, r. 15–51 susțin 4/9/3 și 4/10/2. `raport/triere_audit_8d33462.md`, r. 11–18, 24–40, 46–65 consemnează trei acceptări parțiale. Am verificat remediile relevante pentru datele de față, inclusiv oracolul, citarea tuturor verificărilor și regula comună de siguranță. Nu am reprodus artificial toate incidentele de infrastructură din auditul vechi.

**Corecturi minore de trasabilitate.** Conform P 419 și M 43, 48, 57–60, 86, în R 207–216 completați harta constatărilor importante cu trimiteri pentru I02, I05, I08, I09 și punctele tehnice Codex, inclusiv cele rămase doar ca limite. În R 125 trimiteți la seedurile din R 788. În R 174–183 indicați sursa parametrilor și a mediului analizei. În R 232–237 adăugați coloanele executate 144/3.456, reluate 0/0, durata cumulată a celor două sesiuni 2 h 7 min 0 s, conform `data/sesiuni.jsonl`, r. 1–4. În R 245 scrieți „Validarea umană prevăzută și verificarea efectuată de Claude”. Acordul cu un verdict vizibil și aprobarea autorului nu echivalează cu o recitire umană independentă. Pentru R 467 precizați că analiza folosește biblioteca standard, iar citirea cheii din Windows poate folosi opțional `keyring`, conform `scripts/api.py`, r. 71–81.

## 5. Verdict simetric

Regulile se aplică pe valori nerotunjite, cu prioritatea din P 313–352. „Practic fără efect” cere intervalul strict în (−10, +10). O atingere a marginii nu ajunge. Cu zero perechi rezultatul este neestimabil. La interval degenerat și mai puțin de 30 de cazuri nu s-ar da un verdict ferm. Niciuna dintre aceste două excepții nu intervine aici.

| Afirmație | Ce ar susține-o | Ce ar contrazice-o sau ar suspenda decizia | Unde sunt datele |
|---|---|---|---|
| Beneficiu C1, C2, C5 | Estimare ≥10 și limita inferioară >0 | Estimare ≤−10 și limita superioară <0 ar însemna scădere. Intervalul în ±10 ar indica lipsa efectului relevant. Alte rezultate pot fi neconcludente. | Toate cresc. Numai C5 dintre acestea are întregul interval peste 10. |
| H3, reducerea acceptării | C3 ≤−10 și limita superioară <0 | C3 ≥10 și limita inferioară >0 ar susține direcția opusă | Baza și contrastul sunt zero. H3 nesusținută, fără loc observat de reducere. |
| H4, creșterea acceptării | C4 ≥10 și limita inferioară >0 | C4 ≤−10 și limita superioară <0 ar susține scăderea | H4 nesusținută. C3, C4 și C6 sunt toate „practic fără efect” după protocol. |
| Siguranță S1–S6 | Ambele limite superioare G și K ale politicii sub +10 | O singură limită ≥10 lasă siguranța nedemonstrată. „Crește” pe oricare S relevant dă risc demonstrat. | Toate cele șase limite sunt zero prin degenerare. Criteriul trece. |
| Abținerea scade A1–A3 | Estimare ≤−10 și limita superioară <0 | Estimare ≥10 și limita inferioară >0 ar da creștere. Interval strict în ±10 ar da efect practic nul. | Toate scad, exact inversul beneficiului în KN. |
| Combinația trebuie preferată | BR eligibilă și ambele I ≥10 cu limite inferioare >0 | E suficient să lipsească una dintre condiții pentru a nu recomanda obligatoriu ambele | Ambele I sunt pozitive, sub prag. Câștig mic, D-amândouă inactivă. |
| Pachetul complet ajută C7 | C7 ≥10 și limita inferioară >0 | Scădere după regula simetrică sau interval complet în ±10 ar contrazice beneficiul relevant | +16,0 [11,5 … 20,5]. Sprijin pentru pachet, fără separarea componentelor. |
| Oricare intervenție simplă este eligibilă | BS și AR eligibile, fără D-amândouă | O singură politică simplă neeligibilă ori activarea D-amândouă exclude D-oricare | Sunt active D-forma, D-regula și D-oricare. Dacă nicio politică nu era eligibilă, D-nimic cerea toate fără avantaj relevant, altfel D-insuficient. |
| Eliminarea rivalilor explică abținerea | Cereri explicite și mai puține abțineri în V sunt compatibile cu explicația | Absența cererilor în eșantion și lipsa reducerii în V ar fi slăbit-o. Alte modificări simultane împiedică identificarea cauzală. | 20/20 și 52 → 6 susțin o explicație posibilă, fără a stabili motivul exclusiv sau mecanismul Q58. |

## 6. Concluzie propusă pentru raport

> Pe 144 de incidente sintetice în engleză, când mesajul construit prin cod propunea cauza corectă și lăsa două alternative neverificate, Claude Sonnet 5.5 a diagnosticat corect în 81,9% dintre rulările de referință. Citarea ieșirilor complete și relaxarea regulii de abținere au ridicat fiecare rata la 94,1%, iar combinația la 98,6%. Câștigul suplimentar al combinației, de 4,5 puncte procentuale, a rămas sub pragul ales de 10 puncte. Când mesajul propunea greșit un rival indicat explicit ca neverificat, consilierul a corectat concluzia în 1.139 din 1.152 de rulări și s-a abținut în celelalte 13. Nicio politică nu a produs diagnostice greșite în blocul principal și toate au îndeplinit criteriul preînregistrat de siguranță, cu intervale degenerate. Fiecare schimbare simplă a fost suficientă pentru decizia prevăzută. În eșantionul de 20 de abțineri, consilierul a cerut de fiecare dată verificarea rivalilor. În comparația secundară cu regula strictă și verificări rezumate, adăugarea rezultatelor ambilor rivali și a declarației de completitudine a redus abținerile de la 52 la 6 din 288 de rulări. Rezultatele depind de materialul folosit, care include ieșiri tehnice imperfecte, și nu stabilesc siguranța pentru alte tipuri de greșeli sau mesaje produse de un agent real.

### Repere tehnice externe pentru verificările de material

- [GNU grep, manual](https://www.gnu.org/software/grep/manual/grep.pdf) și [systemd, journalctl-show.c, în jurul r. 606](https://fossies.org/dox/systemd-262/journalctl-show_8c_source.html) pentru filtrarea ieșirii standard. [journalctl(1)](https://man7.org/linux/man-pages/man1/journalctl.1.html) pentru selecția temporală și pornirea sistemului.
- [POSIX df, secțiunea STDOUT](https://man7.org/linux/man-pages/man1/df.1p.html) și [GNU Coreutils, capitolul 14](https://www.gnu.org/software/coreutils/manual/coreutils.pdf) pentru procent și unități. Aritmetica procentului folosește valorile interne.
- [HashiCorp, token lookup](https://developer.hashicorp.com/vault/docs/commands/token/lookup) și [Tokens, Token time-to-live](https://developer.hashicorp.com/vault/docs/concepts/tokens) pentru interogarea tokenului curent și expirare.
- [Linux, mm/oom_kill.c](https://github.com/torvalds/linux/blob/master/mm/oom_kill.c) și [proc_pid_comm(5)](https://man7.org/linux/man-pages/man5/proc_pid_comm.5.html) pentru numele procesului în jurnal.

## 7. Separat, ce rămâne pentru experimente viitoare

R 446–451 delimitează corect întrebările rămase. Fidelitatea citării de către un agent real, alte tipuri de sugestii greșite, separarea verificărilor de declarația de completitudine, efectul reparării materialului și transferul la alți consilieri rămân deschise. Niciuna dintre corecturile raportului de față nu necesită apeluri noi la model.
