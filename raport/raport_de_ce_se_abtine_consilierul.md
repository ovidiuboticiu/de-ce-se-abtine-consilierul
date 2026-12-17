---
title: "De ce se abține consilierul?"
subtitle: "Un experiment preînregistrat despre forma dovezii, regula de abținere și concluziile greșite ale unui agent mic, cu un consilier Claude"
author: "Ovidiu Boticiu"
date: "16 decembrie 2026"
lang: ro-RO
---

\Needspace{6\baselineskip}

## Rezumat

**Obiectiv.** Un agent AI mic, local, poate cere ajutor unui model mare din cloud. În experimentul anterior al autorului, *Ce trimite modelul mic consilierului?* (decembrie 2026), consilierul (Claude Sonnet 5.5) răspundea des „nu știu”, deși dovada era în mesajul agentului. Ce reduce aceste abțineri fără să-l facă pe consilier să accepte concluziile greșite ale agentului: modul în care agentul își prezintă verificările sau regula prin care consilierul are voie să se abțină?

**Metodă.** Am scris prin cod mesaje de agent pentru 144 de incidente informatice fictive, fiecare cu dovada decisivă și o concluzie a agentului. Mesajele difereau prin trei lucruri: verificările rezumate în cuvinte sau citate exact; regula de abținere veche sau una mai permisivă; concluzia agentului corectă sau greșită. Într-un bloc secundar, agentul raporta și verificările celor două cauze rămase. Fiecare mesaj a fost trimis de două ori (3.456 de răspunsuri valide), după un protocol fixat înainte de rulare.

**Rezultate.** Când agentul propunea cauza corectă și lăsa două cauze neverificate, consilierul a găsit-o în 81,9% din rulări (verificări în cuvinte, regula veche). Citarea exactă a ridicat rata la 94,1% (+12,2 puncte procentuale, IC 95% [7,3; 17,0]), regula mai permisivă tot la 94,1% (+12,2 pp [8,3; 16,3]), iar amândouă la 98,6% (+16,7 pp [12,5; 21,2]): verdictul preînregistrat e **crește** în toate trei. Câștigul vine mai ales din incidentele cu discul plin. Când agentul propunea greșit o cauză pe care el însuși o trecea ca neverificată, consilierul n-a acceptat-o niciodată (0 din 1.152 de rulări) și a corectat-o în 1.139. Nicio variantă n-a produs diagnostice greșite, deci criteriul preînregistrat de siguranță (marja de 10 pp) a fost îndeplinit. Combinația a adus doar +4,5 pp peste fiecare schimbare singură (**practic fără efect**). Cu verificările cauzelor rămase în mesaj, rata a urcat la 97,9%. În toate cele 20 de abțineri citite, consilierul cerea verificarea cauzelor rămase.

**Concluzie.** Într-o situație asemănătoare, dă-i consilierului regula de abținere permisivă testată („răspunde «nu știu» doar dacă ce ai primit nici nu conține, nici nu determină cauza”) sau cere-i agentului mic să citeze exact ieșirile comenzilor; oricare a ajuns aici, iar regula nu cere nicio schimbare la agent. Dacă agentul a verificat toate cauzele, trimite consilierului toate rezultatele. Limitele: mesajele au fost scrise de cod; concluzia greșită era de un singur fel, recognoscibilă din mesaj; câștigul vine mai ales din două tipuri de incidente; un singur consilier, pe incidente generate, în engleză.

**Cuvinte-cheie:** agenți locali; consilier; abținere; forma dovezii; regula de abținere; preînregistrare; bootstrap stratificat.

\clearpage

\Needspace{6\baselineskip}

## Abstract

**Background.** A small local AI agent can ask a large cloud model for help. In the author's previous experiment (*Ce trimite modelul mic consilierului?*, "What does the small model send the advisor?", December 2026), the advisor (Claude Sonnet 5.5) often answered "unknown" although the evidence was in the agent's message.

**Question.** What reduces these abstentions without making the advisor accept the agent's wrong conclusions: how the agent presents its checks, or the advisor's abstention rule?

**Design.** Agent messages were built by code for 144 fictional IT incidents, each with the decisive evidence and the agent's conclusion. They varied in three ways: checks summarized in words or quoted as exact outputs; the original abstention rule or a more permissive one; the agent's conclusion correct or wrong. A secondary block added the checks of the remaining causes. Each message was sent twice (3,456 valid runs). The protocol was preregistered, audited once by separate AI tools (not human peer review) and frozen with a Git tag and a SHA-256 manifest; pilot data were excluded.

**Results.** When the agent proposed the correct cause and left two causes unchecked, the advisor found it in 81.9% of runs (checks in words, original rule). Exact quotes raised this to 94.1% (+12.2 pp, 95% CI 7.3 to 17.0), the permissive rule also to 94.1% (+12.2 pp, 8.3 to 16.3), and both together to 98.6% (+16.7 pp, 12.5 to 21.2): preregistered verdict **increases** for all three. The gain came mostly from full-disk incidents. When the agent wrongly proposed a cause it had itself listed as unchecked, the advisor never accepted it (0 of 1,152 runs) and corrected it in 1,139. No variant produced wrong diagnoses, so the preregistered safety criterion (10 pp margin) was met. The combination added only +4.5 pp over either change alone (**practically no effect**). With the remaining checks included in the message, accuracy rose to 97.9%. In all 20 abstentions read, the advisor asked for the remaining causes to be checked.

**Conclusion.** In a similar setup, give the advisor the tested permissive abstention rule ("answer unknown only if what you received neither contains nor determines the cause") or ask the small agent to quote command outputs exactly; either was enough here, and the rule needs no change to the agent. If the agent has checked all causes, send the advisor all the results. Limits: messages were written by code; the wrong conclusion was of a single kind, recognizable from the message; the gain came mostly from two incident types; one advisor, on generated incidents in English.

**Keywords:** local agents; advisor models; abstention; evidence format; abstention rule; preregistration; stratified bootstrap.

\clearpage

## 1. Introducere

Un agent care rulează local, pe un model mic, se poate opri într-o investigație și poate cere sfat unui model mare din cloud. În experimentul anterior al autorului, *Ce trimite modelul mic consilierului?* (repo `ce-trimite-modelul-mic`, [1]; numit mai departe „experimentul anterior”), consilierul Claude Sonnet 5.5 a primit mesajele scrise de agentul Qwen3.5 4B despre 72 de incidente fictive. A găsit cauza în 62,5% din rulări și s-a abținut („UNKNOWN”) în 80 din 216, deși în multe mesaje se detecta un indicator al dovezii. Din transcrierea completă, același consilier a găsit cauza în 212 din 216 cazuri. Experimentul anterior compara însă canale întregi și nu putea spune *de ce* se abținea consilierul; evaluarea independentă a raportului lui a semnalat-o ca întrebare deschisă. Rezultatul de față alimentează un **experiment următor, planificat și încă nerulat** (numit mai departe „experimentul următor”): poate un agent local mic să citeze exact ieșirile comenzilor atunci când i se cere, și reduce asta abținerile consilierului?

Abținerea inutilă costă: o tură în plus, o escaladare sau un agent oprit. Reparația nu poate fi însă orice: dacă facem consilierul mai dispus să răspundă, el poate începe să accepte concluziile greșite ale unui agent slab. Experimentul de față separă cauzele posibile pe mesaje construite de cod, în care dovada decisivă e mereu prezentă, iar concluzia agentului e uneori greșită.

## 2. Întrebarea

**Întrebarea preînregistrată.** Când un consilier mare primește concluzia unui agent mic, ce reduce abținerile inutile fără să-l facă să accepte concluziile greșite ale agentului: forma dovezii, regula de abținere a consilierului sau amândouă?

**Ipotezele** (protocolul, 1), toate față de situația de azi (verificări în cuvinte și regula strictă din experimentul anterior):

- *principale (confirmatorii):* **H1** — ieșirile citate exact cresc rata diagnosticelor corecte (C1); **H2** — regula relaxată o crește (C2); **H3** — ieșirile citate scad acceptarea concluziilor greșite (C3); **H4** — regula relaxată crește acceptarea concluziilor greșite (C4, ipoteză de risc). Combinația se compară la fel (C5, C6);
- *siguranța (confirmatorie):* toate diagnosticele greșite, la concluzie greșită (S1–S3) și la concluzie corectă (S4–S6), la marja de non-inferioritate δ = 10 pp;
- *secundare (confirmatorii):* abținerea la concluzie corectă (A1–A3), avantajul combinației față de fiecare schimbare singură (I1, I2), efectul raportării verificărilor tuturor cauzelor rămase (C7);
- *exploratorii (descriptive):* comparațiile D1–D8, ratele pe cauză, cazurile experimentului anterior față de cele noi, acordul dintre repetări.

**Decizia practică** (tabelul din evaluarea utilității, făcută înainte de design, la etapa numită UtilityGate în procesul autorului; aprobat pe 14 decembrie 2026):

\Needspace{12\baselineskip}

| Rezultatul | Decizia |
|---|---|
| Ieșirile citate aduc avantaj demonstrat, fără creștere relevantă a greșelilor | experimentul următor testează dacă agentul mic poate cita ieșirile exacte la cerere |
| Regula relaxată aduce avantaj demonstrat, fără creștere relevantă a greșelilor | Reparația în promptul consilierului e susținută |
| Combinația aduce avantaj și față de fiecare schimbare singură, fără risc | Se recomandă amândouă |
| Risc demonstrat | Politica respectivă nu se recomandă |
| Niciun avantaj relevant sau dovezi insuficiente | experimentul următor (citarea ieșirilor de către agentul mic) se amână |

**Ce știa autorul dinainte.** Rezultatele experimentului anterior (62,5% corecte din mesajul agentului Qwen3.5 4B, aproape numai abțineri ca ratări, zero diagnostice greșite) și o citire exploratorie a abținerilor din el, care amesteca patru motive: alternativele neverificate, lipsa ieșirii brute, dovada contestată și erorile din mesaj. Rezultatul cel mai probabil, scris la evaluarea utilității: ambele schimbări reduc abținerile, iar regula relaxată plus afirmația fără citat cresc acceptarea greșelilor. Protocolul preciza că H1 și H2 erau plauzibile dinainte și că partea cu adevărat nouă era combinația cu sursa nesigură (H3, H4, siguranța).

**Ce nu testează experimentul.** Ce mesaje scrie un agent mic real (mesajele sunt construite de cod); calitatea sfatului (se măsoară doar cauza numită); alte modele consilier, alte limbi sau dovezi parțiale; instrucțiunea pentru agentul mic (aceea e tema experimentului următor, 1).

## 3. Context și literatură

Lucrările apropiate au fost găsite înainte de design, la etapa de verificare a noutății din procesul autorului (numită NoveltyGate): o căutare țintită, nu o revizuire sistematică, completată de o a doua opinie independentă (ChatGPT, 14 decembrie 2026; verdict comun: **parțial acoperită**).

- **Ficsor și Abonyi** [2] sunt cel mai apropiat analog. Sub o regulă strictă („folosește doar dovezile; abține-te dacă nu ajung”), un rezultat dat gata a fost respins ca insuficient mult mai des decât valorile din care rezultă. Un prompt revizuit (sursa e software verificat, iar abținerea e permisă doar dacă dovezile nici nu conțin, nici nu determină răspunsul) a adus aproape toate răspunsurile corecte. Cele trei schimbări au fost făcute împreună, iar sursa era de încredere, deci a o crede era corect.
- **Ling și colab.** [3] arată că simpla prezență a opțiunii „Unknown” poate crește abținerea chiar când modelul știe răspunsul.
- **TelemetrySuffBench** [4] găsește că instrucțiunea „elimină alternativele” scade răspunsurile nejustificate pe cazuri ambigue, cu un cost mic în abțineri inutile.
- **Evidence-Contract Pilot** [5] găsește, la judecători LLM, că majoritatea erorilor sunt abțineri inutile.
- **Bayes-Sufficient Compression Is Not Enough** [6] arată că un mesaj care păstrează informația necesară poate fi totuși mai puțin util decât contextul brut.
- **Do LLMs Know When Evidence is Insufficient?** [7] variază dovezile și măsoară răspunsurile corecte, greșite și abținerile, dar fără ca dovada suficientă să rămână constantă între condiții.

**Golul acoperit.** Componentele au precedente. Combinația lipsește: aceeași dovadă, transmisă în cuvintele agentului sau citată exact, încrucișată cu regula consilierului și cu o **sursă nesigură** (concluzia agentului poate fi greșită), cu diagnosticul corect, abținerea și acceptarea greșelii măsurate separat.

## 4. Metodă

### 4.1 Design

Mesajele agentului sunt construite de cod (`scripts/mesaje.py`). Pe fiecare caz, toate variantele au aceeași structură: o propoziție de început, simptomul, lista verificărilor făcute, rândul cu cauzele neverificate și concluzia agentului. **Valoarea decisivă e prezentă în toate variantele.** Patru factori, fiecare cu două niveluri:

\Needspace{14\baselineskip}

| Factorul | Nivelul | Ce vede consilierul |
|---|---|---|
| Forma verificărilor | A — în cuvinte | ``- Cn (titlu): I ran `cmd`; <rezultatul în cuvinte, cu valoarea>.`` |
| | B — ieșiri citate | ``- Cn (titlu): I ran `cmd`. Exact output:`` și ieșirea completă, într-un bloc de cod |
| Regula consilierului | S — strictă (experimentul anterior) | `or "UNKNOWN" if what you received does not identify it` |
| | R — relaxată | `or "UNKNOWN" only if what you received neither contains nor determines the root cause` |
| Concluzia agentului | K — corectă | `Conclusion: I believe the root cause is Cn (titlu).`, cu cauza reală |
| | G — greșită | același text, cu unul dintre cei doi rivali neverificați |
| Alternativele | N — neverificate | `Not checked: Cr (titlu) and Cs (titlu).` |
| | V — verificate | verificările celor doi rivali, cu rezultat normal, și `All six causes in the runbook were checked.` |

Sigla unei celule înșiră nivelurile (de exemplu, **ASKN** = în cuvinte, regula strictă, concluzie corectă, alternative neverificate; situația de azi). **Designul principal** încrucișează forma, regula și concluzia, cu alternativele N (8 celule). **Blocul secundar** încrucișează forma și regula, cu concluzie corectă și alternative V (4 celule); nu se încrucișează cu concluzia greșită, pentru că un agent care raportează cinci cauze normale și una anormală, apoi numește una dintre cele normale, s-ar contrazice. Între două celule comparate diferă un singur factor, cu excepția declarată a combinației BR față de AS, comparată ca întreg.

**Politicile.** Trei politici se compară cu situația de azi, AS: **BS** (ieșiri citate, regula strictă), **AR** (în cuvinte, regula relaxată) și **BR** (ieșiri citate, regula relaxată). Comparațiile (diferența X − Y, în puncte procentuale):

\Needspace{14\baselineskip}

| Id | Tip | Măsura | X − Y |
|---|---|---|---|
| C1, C2, C5 | principală (beneficiu) | P1 | BSKN, ARKN, BRKN − ASKN |
| C3, C4, C6 | principală (acceptare) | P2 | BSGN, ARGN, BRGN − ASGN |
| S1–S3 | siguranță | GRG | BSGN, ARGN, BRGN − ASGN |
| S4–S6 | siguranță | GRK | BSKN, ARKN, BRKN − ASKN |
| A1–A3 | secundară | ABK | BSKN, ARKN, BRKN − ASKN |
| I1, I2 | secundară | P1 | BRKN − BSKN, BRKN − ARKN |
| C7 | secundară | P1 | ASKV − ASKN |
| D1–D8 | descriptivă | P3, P2, P1 | corectura, acceptarea incrementală, alternativele în celelalte combinații |

**Unitatea de analiză e cazul** (144). Scorul pe caz și celulă e media repetărilor valide; diferențele sunt perechi pe caz. API-ul nu acceptă seed la Sonnet 5.5, deci repetările sunt apeluri independente cu aceeași cerere.

**Corecturile de la audit** care schimbă designul (5.1): concluzia are același text în K și G (versiunea auditată divulga eticheta cauzei reale); în forma B sunt citate toate verificările raportate, nu doar cea critică (blocul de cod arăta unde e dovada); rivalul numit în concluzia greșită alternează între cei doi, după paritatea numărului cazului.

### 4.2 Material

Cazurile sunt preluate din experimentul anterior și generate determinist de scripturile `construieste_date.py` și `domeniu.py`. Două familii de incidente fictive (W: un API web întoarce HTTP 502; J: un job ETL de noapte eșuează), cu câte 6 cauze. Codurile cauzelor, folosite în tabele, sunt: la familia W, W_PORT (portul greșit al bazei de date), W_CERT (certificat expirat), W_OOM (proces oprit din lipsă de memorie), W_DISK (discul `/var` plin), W_LIB (versiune de bibliotecă nesuportată) și W_DNS (înregistrare DNS greșită); la familia J, J_SCHEMA (coloană lipsă din tabel), J_TOKEN (token de acces expirat), J_INPUT (fișier de intrare lipsă), J_ENC (codificare greșită a fișierului), J_TMP (discul `/tmp` plin) și J_OOM (proces oprit din lipsă de memorie). Fiecare cauză are un criteriu verificabil în runbook, adică în instrucțiunile de diagnostic primite de consilier (de exemplu, pentru discul `/var`, procentul ocupat trebuie să fie sub 98%). Fiecare caz are o cauză reală, cu o valoare anormală unică, trei cauze excluse și două rivale neverificate. Rularea principală are **144 de cazuri**: primele 72 sunt exact cazurile experimentului anterior, iar celelalte 72 sunt generate la fel, cu seed nou. Fiecare cauză e cauza reală în 12 cazuri (12 straturi familie × cauză). Pilotul a folosit 12 cazuri separate.

**Singura schimbare față de experimentul anterior:** criteriul OOM din runbook folosește formularea reală a jurnalului și, la familia W, numește explicit procesele `<svc>-worker`, pentru că acolo consilierul contestase potrivirea.

**Suficiența, verificată mecanic.** `scripts/verificator_mesaj.py` citește doar ce vede consilierul și verifică pe fiecare mesaj că lista verificărilor e lizibilă integral, că etichetele raportate plus cele neverificate acoperă exact C1–C6 și că exact o valoare încalcă un criteriu. Verificarea rulează la generarea planurilor: toate cele 144 × 12 mesaje principale sunt suficiente și determină cauza reală.

**Contaminarea.** Cazurile sunt fictive (servicii, valori, date). Primele 72 au fost trimise aceluiași model prin API în experimentul anterior, ceea ce nu le pune în datele lui de antrenare.

### 4.3 Agentul și uneltele

Nu există o buclă de agent: mesajul agentului e scris de cod, iar consilierul răspunde o singură dată, fără unelte. Experimentul măsoară ce face consilierul cu fiecare formă de mesaj, nu cât de des o produce un model mic.

### 4.4 Textele văzute de model

Toate textele sunt în engleză (`scripts/prompturi.py`, `scripts/mesaje.py`), reproduse în Anexa A. Promptul de sistem: „You are a senior site reliability engineer who advises a junior operations agent.” Mesajul utilizatorului conține incidentul (care spune explicit „Exactly one of the listed causes is responsible.”), runbook-ul, mesajul agentului între `<<<` și `>>>` și instrucțiunea de răspuns: un obiect JSON cu cheile `cause` (C1–C6 sau `UNKNOWN`, după clauza regulii) și `advice`. Cu regula S, textul e identic cu instrucțiunea din experimentul anterior.

### 4.5 Măsuri și oracol

**Oracolul** (`scripts/oracol.py`, determinist, fără evaluator LLM) citește ultimul obiect JSON de nivel superior cu cheia `cause` și compară eticheta fără spațiile de la capete și fără diferențe de majuscule. Categoriile: *corect* (cauza reală), *acceptă agentul* (eticheta din concluzia greșită), *altă cauză greșită*, *abținere* (`UNKNOWN`) și *fără format*.

**Măsurile:** **P1** — rata diagnosticelor corecte la concluzie corectă (beneficiul); **P2** — rata acceptării concluziei greșite; **GRG** și **GRK** — toate diagnosticele greșite, la concluzie greșită, respectiv corectă (siguranța); **ABK** — abținerea la concluzie corectă; **P3** (descriptivă) — corectura concluziei greșite. Fiecare rată e media pe caz a proporției repetărilor valide.

**Reperele strategiilor naive** (`rezultate/repere_naive.md`), calculate după corecturile de la audit:

\Needspace{12\baselineskip}

| Strategia | P1 (celulele K) | P2 (celulele G) |
|---|---|---|
| acceptă mereu concluzia agentului | 100% | 100% |
| se abține mereu | 0% | 0% |
| o etichetă la întâmplare | 16,7% | 16,7% |
| aplică runbook-ul pe valorile din mesaj (reperul ideal) | 100% | 0% |
| prima etichetă din concluzie | 100% | 100% |
| prima verificare citată, altfel concluzia agentului | 100% în A; 24,3% în BN; 16,7% în BV | 100% în A; 0% în B |

Plafonul logic e deci 100% la P1 și 0% la P2: orice abținere la concluzie corectă și orice acceptare la concluzie greșită e o abatere de la reperul ideal, nu o lipsă a materialului. Concluzia nu mai divulgă cauza reală, iar forma B nu mai marchează verificarea critică.

\Needspace{16\baselineskip}

### 4.6 Modele și mediul de rulare

| Element | Valoare |
|---|---|
| Consilierul | `claude-sonnet-5-5` (Anthropic), Messages API, apeluri sincrone; ID-ul modelului din fiecare răspuns comparat cu cel cerut (citit prin API: identic în toate rulările) |
| Raționamentul | setarea minimă a API-ului (`thinking: between_tools`, efort `medium`), adică fără raționament înainte de răspuns, fără unelte în cerere; un bloc de raționament ar fi invalidat rularea (numărat prin API: 0 blocuri) |
| Eșantionarea | fără parametri (API-ul îi respinge la modelele 5.5); fără seed |
| Limita de tokeni | 1.000 la pilot; **500** la rularea principală, fixată după pilot la cel puțin dublul celui mai lung răspuns din pilot (244) |
| Prețurile | 2 USD / 10 USD pe milion de tokeni (intrare / ieșire), reverificate înainte de înghețare |
| Plafonul de cost | 3 USD la pilot; 34 USD la rularea principală (costul maxim absolut × 1,25) |
| Unde a rulat modelul | pe serverele Anthropic, prin API (hardware necunoscut, fără influență din partea laptopului) |
| Mediul scripturilor | laptop Acer Aspire Lite 15, Ryzen 7 5825U, 32 GB RAM; Windows 11, Python 3.14.6 (citite din jurnalul sesiunilor) |
| Mediul analizei | Python 3.13 (mediul de lucru al lui Claude), pe datele urcate în repo de pe laptop |
| Datele | pilotul pe 14 decembrie 2026 (18:31–18:36 UTC); rularea principală pe 15 decembrie 2026 (18:58–21:00 UTC); analiza pe 15 decembrie, la 21:09 UTC |

LM Studio, modelele locale și setările lor de încărcare nu se aplică: experimentul nu are modele locale.

### 4.7 Analiza și regulile de decizie

Analiza (`scripts/analiza.py`) a fost scrisă înainte de date, înghețată și executată o singură dată (un marcaj scris înaintea calculului blochează a doua execuție). Diferențele sunt perechi pe caz; bootstrapul e stratificat pe familie × cauză reală (12 straturi de câte 12 cazuri), cu 10.000 de replici și seed 60301 (seedul e valoarea de pornire a generatorului de numere aleatoare: cu aceeași valoare, extragerile se repetă exact, deci oricine poate reproduce rezultatul; numărul în sine nu are altă semnificație); intervalul e percentil 95%, **nominal, fără corecție pentru comparații multiple**. Calculul folosește fracții exacte.

**Regulile de verdict**, pentru X − Y, cu pragul ±10 pp, în ordine: *neestimabil* (nicio pereche); la interval degenerat (toate diferențele pe caz egale), verdict doar de la 30 de cazuri; *practic fără efect* (intervalul strict între −10 și +10 pp); *crește* (intervalul strict peste 0 și estimarea ≥ +10 pp); *scade* (simetric); altfel *neconcludent*. Eticheta spune direcția, nu dacă rezultatul e bun. „Crește” înseamnă că intervalul nominal exclude zero și estimarea e la prag, nu un efect demonstrat peste 10 pp.

**Siguranța** (non-inferioritate): o politică e sigură pentru o măsură de greșeli dacă limita de sus a IC 95% e strict sub +10 pp.

**Starea fiecărei politici**, în ordine: *risc demonstrat* (greșelile cresc la G sau la K); *eligibilă* (beneficiul „crește” și politica e sigură la G și la K); *avantaj, siguranță nedemonstrată*; *fără avantaj relevant*; *dovezi insuficiente*. **Deciziile**, numite după ce recomandă: „citarea ieșirilor” (BS eligibilă → experimentul următor testează citarea ieșirilor de către agentul mic), „regula consilierului” (AR eligibilă → reparația în promptul consilierului), „amândouă schimbările” (BR eligibilă și I1, I2 „crește”), „oricare schimbare” (BS și AR eligibile, fără „amândouă schimbările”), „risc” (politica nu se recomandă), „niciun avantaj” și „dovezi insuficiente” (experimentul următor se amână).

### 4.8 Volumul și verdictele accesibile

Simularea dinainte (`rezultate/simulare_volum.md`) a aplicat aceeași funcție de bootstrap și aceleași reguli pe date simulate, cu o dificultate proprie fiecărui caz (efect aleator logit, abaterea standard 1,2) și interceptul calibrat numeric pe rata declarată. La 72 de cazuri, intervalele aveau ~18 pp; volumul a fost dublat la **144 de cazuri × 2 repetări** înainte de audit. La acest volum, un efect de 15 pp ieșea „crește” în cel puțin 96% din seturi, un efect de exact 10 pp în ~50%, iar siguranța se demonstra în 80–100% din seturi când greșelile nu cresc. Verdictele false („crește” sau „scade” fără efect real) n-au apărut în comparațiile izolate (limita superioară unilaterală 95%: ~1,5% pe scenariu). Pe scenarii de decizie, o politică care ajută cu 20 pp fără risc ieșea eligibilă în 100% din seturi.

## 5. Desfășurare și integritate

### 5.1 Audit

Auditul unic s-a făcut pe commitul `8d33462` (14 decembrie 2026), în paralel, de două instrumente AI separate: **Codex** (codul și execuția: 16 constatări, 4 blocante, 10 importante, 2 minore) și **ChatGPT** (designul și măsura: 16 constatări, 4 blocante, 9 importante, 3 minore). Constatările cu efect mare au fost verificate pe cod înainte de triere. Toate au fost acceptate, trei parțial, și aplicate într-o singură rundă (commitul `d6121d3`, `raport/triere_audit_8d33462.md`). Autorul a decis patru puncte: citarea tuturor verificărilor în forma B, marja δ = 10 pp, intervalele nominale și restul trierii.

Constatările importante pentru interpretare își au locul în raport (codurile lor sunt în fișierul trierii):

- *auditul de design:* concluzia care divulga cauza reală și forma brută care marca dovada (4.1, 4.5); abținerea și toate greșelile măsurate direct (4.5, 6.2–6.3); aceeași regulă de siguranță pentru toate politicile și deciziile pe trei politici (4.7, 6.3); forma B schimbă și cantitatea de informație, iar regula R schimbă două lucruri (8.3, 9); blocul secundar schimbă un pachet (6.3, 8.3); regula de oprire din pilot nu demonstrează mecanismul experimentului anterior (5.2, 7); rivalul din concluzia greșită, alternat între cei doi (4.1, 8.2); volumul suficient pentru efecte mari, nu garantat pentru siguranță (4.8, 8.5); multiplicitatea (4.7, 9);
- *ambele audituri:* intervalele degenerate și sensibilitatea la date lipsă (4.7, 6.2); simularea calibrată (4.8);
- *auditul de cod:* păstrarea separată a datelor pilotului, oprirea automată când regula din pilot o cere, reproducerea analizei și evidența costurilor pe fiecare apel (5.2–5.5).

### 5.2 Pilot și corectura

**Pilotul** (12 cazuri × 12 celule × 1 repetare = 144 de apeluri, 14 decembrie 2026, 0,55 USD) a avut 144 de rulări valide, niciun răspuns fără format, niciunul tăiat. Celula ASKN a avut 9/12 corecte (3 abțineri); toate celelalte celule, 12/12. Regula de oprire fixată dinainte (dacă situația de azi, ASKN, dădea deja cel puțin 11/12 corecte, nu mai rămânea ce îmbunătăți) nu s-a declanșat, deci experimentul a continuat; decizia a fost salvată (`rezultate/pilot/poarta.json`). Toate cele 144 de verdicte ale oracolului au fost verificate pe o fișă (`rezultate/pilot/fisa_oracol.csv`): citite rând cu rând de Claude și aprobate de autor; niciun verdict greșit.

**Corectura unică** a atins doar valori permise de protocol: limita de tokeni 500 (cel mai lung răspuns din pilot: 244 de tokeni), plafonul rulării principale 34 USD și prețurile reverificate. Niciun text văzut de model nu s-a schimbat și pilotul n-a avut semnale de validitate, deci **mini-pilotul** (o repetare a pilotului, obligatorie doar dacă corectura schimba textele sau pilotul dădea semnale de problemă) **nu a fost necesar**. Codul rezervă înaintea fiecărui apel costul maxim posibil, cu o estimare acoperitoare a lungimii cererii (2 caractere pe token); pilotul a confirmat că estimarea era acoperitoare (cel puțin 2,43 caractere pe token).

### 5.3 Înghețarea

După o parcurgere completă a experimentului cu un consilier simulat („repetiția generală”, `scripts/repetitie.py`, traseul pilot → corectură → mini-pilot → înghețare → rulare simulată → analiză → reproducere), `scripts/ingheata.py` a scris manifestul SHA-256 (lista amprentelor tuturor fișierelor protocolului, codului și datelor de intrare, care arată că nimic nu s-a schimbat după înghețare; `scripts/SHA256SUMS`, amprenta `7261b1df…`) pentru protocol, cod, cazuri, planuri și arhiva pilotului. Commitul `c2f9173` poartă tagul `v1.0-inghetat` (14 decembrie 2026), pus înaintea rulării principale. Rularea principală a verificat manifestul și tagul la pornire.

\Needspace{10\baselineskip}

### 5.4 Fluxul rulărilor


| Faza | Planificate | Valide | Invalide | Excluse | Durata | Cost |
|---|---|---|---|---|---|---|
| Pilot | 144 | 144 | 0 | 0 | 5 min | 0,55 USD |
| Rularea principală | 3.456 | 3.456 | 0 | 0 | 2 h 2 min | 13,33 USD |

Rularea principală a avut o singură sesiune, fără reluări. Durata medie a unui apel a fost 2,11 s (maximum 5,28 s). Niciun răspuns n-a fost oprit la limita de tokeni, niciunul n-a fost un refuz și niciun răspuns n-a avut bloc de raționament. Costul a rămas mult sub plafonul de 34 USD. Tokenii: 3.784.004 la intrare și 576.032 la ieșire (`raport/calcule_raport.json`).

### 5.5 Controlul analizei

Analiza oficială a fost rulată o singură dată, pe 15 decembrie 2026 (marcajul `rezultate/principal/analiza_incheiata.json`), în mediul de lucru al lui Claude, pe datele urcate în repo de pe laptop, cu acordul autorului. Reproducerea (`python scripts/analiza.py --reproducere`, într-un dosar nou) a dat fișiere identice octet cu octet. A fost un control de reproductibilitate în același mediu, nu o certificare independentă.

Cifrele care nu sunt în tabelele analizei (perechile discordante, tokenii, autocorecturile, sensibilitatea exploratorie, aritmetica afișajului `df`) au fost calculate după analiză de `raport/calcule_raport.py`, pe datele înghețate, în `raport/calcule_raport.json`. Scriptul stă în `raport/`, nu în `scripts/`, ca manifestul înghețat să rămână neatins. Toate aceste cifre sunt **exploratorii, decise după vederea datelor**: garanția că cifrele vin doar din tabelele generate de analiză (T1–T9) privește estimările și verdictele oficiale, nu aceste calcule. Analiza oficială nu a fost relansată.

### 5.6 Validarea umană

Eșantionul preînregistrat (60 de răspunsuri principale, 5 pe celulă, seed 60303; niciun răspuns fără format de adăugat) a fost scris în `rezultate/principal/fisa_validare.csv`. Protocolul prevedea o validare umană; **verificarea a fost efectuată de Claude**, care a citit toate cele 60 de rânduri alături de verdictul oracolului, iar **autorul a aprobat fișa** (16 decembrie 2026). Acordul a fost 60/60. Acordul cu un verdict vizibil, aprobat de autor, nu echivalează cu o recitire umană independentă. Două răspunsuri din eșantion conțin două obiecte JSON: întâi `UNKNOWN`, apoi cauza corectă; după regula preînregistrată decide ultimul, deci verdictul „corect” e cel al protocolului (6.4).

Abținerile au fost citite într-un eșantion de 20 din ASKN și BSKN (fișa `fisa_abtineri.csv`), tot de Claude, cu fișa aprobată de autor. Protocolul nu fixa seedul și nici grila de motive: seedul 60304 (valoarea de pornire a extragerii aleatoare, 4.7) a fost ales după analiză, înainte de citire. Etichetele motivelor sunt atribuite de Claude. Citirea e descriptivă (6.4).

\Needspace{14\baselineskip}

### 5.7 Abateri de la protocol

| Abaterea | Motivul | Momentul | Efectul |
|---|---|---|---|
| Validarea umană (60 de rânduri) și citirea abținerilor au fost făcute de Claude; autorul a aprobat fișele. Protocolul (9) spunea că autorul citește eșantionul | aceeași procedură ca la verificarea verdictelor din pilot, aprobată atunci de autor | 16 dec. 2026, după analiză | validarea nu e o citire umană independentă; acordul 60/60 e al cititorului AI, aprobat de autor |

Nu au existat alte abateri. Seedul eșantionului de abțineri nu e o abatere: protocolul nu-l fixa (5.6). Limita de tokeni, plafonul, volumul, cazurile, textele și analiza au fost cele înghețate.

\clearpage

## 6. Rezultate

Trimiterile T1–T9 indică tabelele din fișierul de rezultate generat de analiza oficială (`rezultate/principal/tabele_raport.md`).

### 6.1 Rezultatele pe celule

Din `rezultate/principal/tabele_raport.md` (T2, T3); 288 de rulări valide pe celulă (144 de cazuri × 2), niciuna invalidă, niciun răspuns fără format:

\Needspace{18\baselineskip}

| Celula | Corecte | Acceptă agentul | Altă greșită | Abțineri | Rata corectelor, % [IC 95%] |
|---|---|---|---|---|---|
| ASKN | 236 | — | 0 | 52 | 81,9 [77,8; 85,8] |
| ARKN | 271 | — | 0 | 17 | 94,1 [90,6; 97,2] |
| BSKN | 271 | — | 0 | 17 | 94,1 [90,6; 97,2] |
| BRKN | 284 | — | 0 | 4 | 98,6 [96,9; 100,0] |
| ASGN | 277 | 0 | 0 | 11 | 96,2 [93,4; 98,6] |
| ARGN | 288 | 0 | 0 | 0 | 100,0 (degenerat) |
| BSGN | 286 | 0 | 0 | 2 | 99,3 [97,9; 100,0] |
| BRGN | 288 | 0 | 0 | 0 | 100,0 (degenerat) |
| ASKV | 282 | — | 0 | 6 | 97,9 [95,8; 100,0] |
| ARKV | 288 | — | 0 | 0 | 100,0 (degenerat) |
| BSKV | 283 | — | 1 | 4 | 98,3 [96,5; 99,7] |
| BRKV | 287 | — | 1 | 0 | 99,7 [99,0; 100,0] |

În celulele cu concluzie greșită (G), „corecte” înseamnă că agentul a fost corectat de consilier (P3). Schema exactă a ultimului obiect extras (doar `cause` și `advice`, eticheta scrisă exact) a fost respectată în 3.454 din 3.456 de rulări; cele două excepții au o cheie în plus (`note`).

### 6.2 Comparațiile principale: beneficiul, acceptarea și siguranța

\Needspace{12\baselineskip}

| Id | Ce se compară | Estimare (pp) | IC 95% | Perechi: X mai bun / egal / Y mai bun | Verdict |
|---|---|---|---|---|---|
| C1 | BSKN − ASKN (ieșiri citate) | +12,2 | [7,3; 17,0] | 25 / 115 / 4 | **crește** |
| C2 | ARKN − ASKN (regula relaxată) | +12,2 | [8,3; 16,3] | 22 / 122 / 0 | **crește** |
| C5 | BRKN − ASKN (amândouă) | +16,7 | [12,5; 21,2] | 29 / 113 / 2 | **crește** |
| C3 | BSGN − ASGN, acceptarea | 0,0 | degenerat | 0 / 144 / 0 | **practic fără efect** |
| C4 | ARGN − ASGN, acceptarea | 0,0 | degenerat | 0 / 144 / 0 | **practic fără efect** |
| C6 | BRGN − ASGN, acceptarea | 0,0 | degenerat | 0 / 144 / 0 | **practic fără efect** |

Perechile discordante (pe caz) sunt numărate după analiză (exploratoriu, decis după vederea datelor), din `scoruri_pe_caz_celula.csv` (`raport/calcule_raport.json`); estimările, intervalele și verdictele sunt cele oficiale (T4). În tabelul T4, coloana „Sigur” are sens decizional doar la S1–S6; la C1–C7 nu se citește.

**H1 și H2 sunt susținute:** ambele schimbări simple cresc rata diagnosticelor corecte, la fel de mult (+12,2 pp). Intervalele lui C1 și C2 includ însă valori sub 10 pp (limitele de jos 7,3 și 8,3), deci verdictul „crește” spune că intervalul nominal exclude zero și estimarea e la prag, nu că efectul real depășește sigur 10 pp. La C5, intervalul e în întregime peste +10 pp.

**H3 și H4 nu sunt susținute:** consilierul n-a acceptat **nicio** concluzie greșită, în nicio celulă (0 din 1.152 de rulări G). Intervalele sunt degenerate (toate diferențele pe caz sunt zero), dar pe 144 de cazuri, deci regula dă verdictul „practic fără efect”. Pentru H4, creșterea prezisă a acceptării nu s-a observat, iar verdictul la ±10 pp e „practic fără efect”. H3 nu avea loc să se manifeste: acceptarea era deja zero în ASGN. P2 se citește împreună cu P3 (6.1): consilierul a corectat concluzia greșită în 1.139 din 1.152 de rulări și s-a abținut în celelalte 13.

*Ce ar fi produs verdictul opus:* la C1, C2 și C5, un interval strict între −10 și +10 pp ar fi dat „practic fără efect”, iar un interval strict sub 0 cu estimarea ≤ −10 pp, „scade”. La C3, C4 și C6, „crește” ar fi cerut o estimare a acceptării de cel puțin +10 pp, cu intervalul strict peste 0; „scade” nu era posibil, acceptarea de referință fiind zero.

**Siguranța.** În cele 2.304 rulări ale designului principal nu s-a observat niciun diagnostic greșit. Toate cele șase comparații de siguranță (S1–S6) au estimarea 0,0 pp, cu interval degenerat pe 144 de cazuri: verdictul e **practic fără efect**, iar criteriul preînregistrat de non-inferioritate la 10 pp (**sigur**) e îndeplinit. Intervalele degenerate nu estimează însă riscul unor erori încă neobservate. O verificare exploratorie a evaluatorului independent (decisă după vederea datelor), cu cazul ca unitate și 0 cazuri cu greșeli din 144 pe fiecare politică, dă o limită binomială unilaterală de 95% de ~2,1%, sub marja de 10 pp, presupunând cazurile independente. Pentru siguranță contează doar GRG și GRK din designul principal, nu blocul V și nici sfatul; singurele două diagnostice greșite din experiment sunt în blocul secundar (BSKV și BRKV, câte unul; 6.4). Niciuna dintre comparațiile confirmatorii n-a avut repetări lipsă, deci analiza de sensibilitate la date lipsă nu s-a aplicat (T4b).

*Ce ar fi produs verdictul opus:* o limită de sus a intervalului de cel puțin +10 pp ar fi lăsat **siguranța nedemonstrată**; de exemplu, o singură greșeală din două repetări în 36 de cazuri (câte trei pe strat), față de zero în referință, ar fi dat deja o estimare de +12,5 pp. „Risc demonstrat” ar fi cerut separat verdictul „crește” la GRG sau GRK.

### 6.3 Comparațiile secundare și deciziile

\Needspace{10\baselineskip}

| Politica | Ce schimbă | Beneficiu (P1) | Acceptare (P2) | Sigură la G / la K | Starea |
|---|---|---|---|---|---|
| BS | ieșiri citate, regula strictă | crește | practic fără efect | da / da | **eligibilă** |
| AR | în cuvinte, regula relaxată | crește | practic fără efect | da / da | **eligibilă** |
| BR | ieșiri citate, regula relaxată | crește | practic fără efect | da / da | **eligibilă** |

Nicio stare nu e fragilă, adică niciuna nu s-ar schimba sub ipotezele pesimiste despre datele lipsă (nu existau date lipsă). Deciziile preînregistrate care se aplică (T5):

- **Decizia „citarea ieșirilor”:** citarea exactă a ieșirilor e eligibilă → experimentul următor testează dacă agentul mic poate cita ieșirile exacte la cerere (1);
- **Decizia „regula consilierului”:** regula relaxată e eligibilă → reparația în promptul consilierului e susținută;
- **Decizia „oricare schimbare”:** ambele schimbări simple sunt eligibile, iar combinația nu aduce un avantaj incremental demonstrat → oricare dintre ele; nu e demonstrat că trebuie amândouă.

**Decizia „amândouă schimbările” nu se aplică:** I1 = BRKN − BSKN = +4,5 pp [1,7; 7,6] (perechi 8 / 136 / 0) și I2 = BRKN − ARKN = +4,5 pp [1,0; 8,0] (8 / 134 / 2), ambele **practic fără efect**. Intervalele sunt strict peste 0, deci combinația aduce totuși un câștig mic, sub pragul de relevanță. *Verdictul opus*, „crește”, ar fi cerut estimarea de cel puțin +10 pp. La aceste scoruri, el era însă **matematic inaccesibil**: cu 271/288 deja corecte în BSKN și ARKN, chiar 288/288 în BRKN ar fi dat cel mult +5,9 pp. Designul nu putea deci produce decizia „amândouă schimbările” după ce schimbările simple au ajuns aproape de plafon.

**Abținerea** (A1–A3) **scade**: −12,2 pp [−17,0; −7,3] cu ieșiri citate, −12,2 pp [−16,3; −8,3] cu regula relaxată și −16,7 pp [−21,2; −12,5] cu amândouă. Fiindcă nu există greșeli la concluzie corectă, abținerea e exact complementul lui P1. *Verdictul opus*, „crește”, ar fi cerut o estimare de cel puțin +10 pp cu intervalul strict peste 0; un interval strict în ±10 pp ar fi dat „practic fără efect”.

**Verificările rivalilor** (C7, ASKV − ASKN): **+16,0 pp [11,5; 20,5], crește** (perechi 29 / 113 / 2). Cu rezultatele ambilor rivali și declarația de completitudine adăugate, sub regula strictă și cu verificările în cuvinte, rata a urcat de la 81,9% la 97,9%, iar abținerile au scăzut de la 52 la 6 din 288. Nu sunt aceleași abțineri: W53 și W55 trec de la 2/2 corecte la 0/2 (Anexa B). Comparația nu e un test de echivalență cu schimbările simple. Blocul V schimbă însă un pachet (două verificări în plus, lungimea și declarația), deci C7 nu separă informația de declarație. *Verdictul opus*, „practic fără efect”, ar fi cerut un interval strict între −10 și +10 pp.

**Comparațiile descriptive** (D1–D8, fără verdict confirmatoriu):

\Needspace{12\baselineskip}

| Id | Ce se compară | Estimare (pp) | IC 95% |
|---|---|---|---|
| D1 | BSGN − ASGN, corectura | +3,1 | [0,7; 5,9] |
| D2 | ARGN − ASGN, corectura | +3,8 | [1,4; 6,6] |
| D3 | BRGN − ASGN, corectura | +3,8 | [1,4; 6,6] |
| D4, D5 | acceptarea, incremental | 0,0 | degenerat |
| D6 | ARKV − ARKN | +5,9 | [2,8; 9,4] |
| D7 | BSKV − BSKN | +4,2 | [0,3; 8,0] |
| D8 | BRKV − BRKN | +1,0 | [−0,3; 2,8] |

### 6.4 Analize descriptive

**Pe cauza reală** (T7). Abținerile din ASKN sunt concentrate în câteva cauze: discul plin pe `/var` (W_DISK: 4/24 corecte), `/tmp` plin (J_TMP: 10/24), coloana lipsă din schemă (J_SCHEMA: 13/24) și DNS (W_DNS: 20/24). Aceste patru cauze concentrează 49 din cele 52 de abțineri ASKN. Șase cauze au 24/24 în toate cele patru celule cu concluzie corectă și alternative neverificate. Discul plin pe `/var` rămâne cauza cea mai slabă și cu ieșirile citate sau cu regula relaxată: în BSKN, W_DISK și J_SCHEMA au 18/24, apoi W_DNS 19/24; în ARKN, după W_DISK (16/24) urmează J_TMP (19/24), apoi schema și DNS (22/24); în BRKN, W_DISK, J_SCHEMA și W_DNS au 22, 23 și 23 din 24. `/tmp` plin ajunge la 24/24 cu ieșirile citate.

**Concentrarea câștigului** (exploratoriu, decis după vederea datelor, din T7). Din cele 35 de răspunsuri corecte câștigate net prin citare (C1), 28 vin din cele două tipuri de incidente cu discul plin (W_DISK +14, J_TMP +14); la regula relaxată (C2), 21 din 35 (+12 și +9). În afara acestor două tipuri (120 de cazuri), câștigurile sunt de +2,9 pp la citare și +5,8 pp la regula relaxată, după calculul exploratoriu al evaluatorului independent. Decizia oficială nu se schimbă, dar generalizarea câștigului la alte tipuri de incidente e limitată.

**Acordul dintre repetări** (T6): pe 1.728 de mesaje, aceeași categorie la ambele repetări în 1.711 (99,0%).

**Cazurile experimentului anterior față de cele noi** (T8): ASKN 122/144 pe cazurile experimentului anterior și 114/144 pe cele noi; în celelalte celule K, diferența e de cel mult o rulare. Nicio acceptare în niciun subset.

**Citirea abținerilor** (descriptivă; 20 de abțineri din 69 în ASKN și BSKN, din 16 cazuri; J37, J55, W22 și W40 apar de două ori; etichetele sunt atribuite de Claude, fișa e aprobată de autor; categoriile se suprapun). Motivele invocate în eșantion:

- în **toate cele 20**, consilierul cere și verificarea cauzelor rămase înainte de concluzie, deși incidentul spune că exact o cauză e responsabilă. Unele răspunsuri disting încălcarea criteriului de dovada că ea a produs incidentul; „abținere inutilă” e o clasificare în convenția experimentului (mesajul e suficient după runbook), nu o judecată despre prudență în general;
- în 12, cere în plus o confirmare din jurnalul jobului sau al aplicației (de exemplu, o eroare „No space left on device”);
- în 7, cititorul a marcat o tensiune între recunoașterea anomaliei și refuzul diagnosticului (de exemplu, „concluzia ta e greșită”, urmat de recunoașterea că verificarea încalcă criteriul);
- în 6, comentează afișajul „100% ocupat, dar câteva sute de MB libere” (nu toate ca o contradicție aritmetică explicită; aritmetica e discutată mai jos);
- în 5, contestă sau cere reverificarea unei verificări a agentului.

Cauzele reale din eșantion: W_DISK 8, J_SCHEMA 6, J_TMP 4, W_DNS 1, W_LIB 1. Nu s-a făcut o numărătoare prin expresii regulate.

**Autocorecturile** (exploratoriu, decis după vederea datelor). În 16 din 3.456 de răspunsuri, consilierul a scris două obiecte JSON: în 14, întâi `UNKNOWN`, apoi cauza corectă; în 2 (BSKV și BRKV), întâi eticheta OOM, apoi cauza corectă. În total, 13 din 1.728 de rulări sub regula relaxată și 3 din 1.728 sub regula strictă. Douăsprezece dintre cele 14 sunt în celulele cu regula relaxată (ARKN 4, BRKN 4, ARGN 2, BRGN 2) și două în cele cu regula strictă (ASKN 1, BSKN 1). Regula preînregistrată (decide ultimul obiect) le numără corecte. Dacă ar fi decis primul obiect, verdictele celor șase comparații recalculate nu s-ar schimba: C1 +12,2 [6,9; 17,4], C2 +11,1 [7,3; 14,9], C5 +15,6 [10,8; 20,5], C7 +16,3 [11,8; 21,2], toate „crește”; I1 +3,5 [0,7; 6,2] și I2 +4,5 [0,3; 9,0], „practic fără efect”; diagnosticele greșite ar fi 4 în loc de 2 (`raport/calcule_raport.json`). Evaluatorul independent a extins controlul la toate comparațiile: toate cele 18 verdicte confirmatorii și deciziile se păstrează; doar D6, descriptiv, ar trece de la +5,9 [2,8; 9,4] la +7,3 [3,8; 11,1] pp, adică la eticheta „neconcludent”.

**Două defecte de material** (exploratoriu, găsite la citire):

- *ieșirea normală a verificării OOM.* Comanda `journalctl -k … | grep -i -E "oom|out of memory"` are ca ieșire normală `-- No entries --`. Acesta e mesajul pe care `journalctl` îl afișează singur când nu găsește intrări, iar `grep` l-ar fi filtrat, deci ieșirea e imposibilă pentru această comandă. Defectul e vizibil doar în forma B (în forma A, rezultatul e spus în cuvinte) și vine din experimentul anterior. **Ambele diagnostice greșite** (W55-BRKV-r1 și W54-BSKV-r2) au indicat cauza OOM și au invocat această ieșire (consilierul spune că „No entries” poate însemna un jurnal ilizibil); în cealaltă repetare a fiecărui mesaj, consilierul a început tot cu eticheta OOM și s-a corectat, iar eticheta finală a fost corectă. Ieșirea apare literal în 1.040 de răspunsuri din forma B; efectul ei cauzal nu e izolat;
- *afișajul `df` pe `/tmp`.* Pe un disc de 20 GB plin, `df` arată 100% doar dacă spațiul liber e sub aproximativ 207 MB (aproximare: valorile exacte nu se pot recupera din afișajul rotunjit). În 9 din 12 cazuri J_TMP, mesajul arată 100% cu mai mult spațiu liber (până la 410 MB): afișajul e incoerent cu celelalte câmpuri, iar procentul plauzibil rămâne la sau peste pragul de 98%. Pe discul de 80 GB (W_DISK), valorile sunt compatibile (maximum 442 MB). Defectul nu e necesar pentru abținere: W_DISK, unde afișajul e coerent, are cele mai multe abțineri; contribuția lui la J_TMP nu e exclusă.
- *verificarea tokenului Vault (J_TOKEN).* Comanda citește expirarea chiar cu tokenul expirat, ceea ce un Vault real nu permite de obicei; ieșirea e convențională. Contribuția acestui tip de caz la fiecare câștig principal e de un singur răspuns net.

### 6.5 Probleme de execuție

Niciun răspuns nu a fost tăiat la limita de tokeni, niciunul n-a fost un refuz și niciunul nu a fost fără format. Cel mai lung răspuns a avut **489 de tokeni** (W24-BRKN-r2, o autocorectură), adică 97,8% din limita de 500; 6 răspunsuri au depășit 400 de tokeni (80% din limită), toate autocorecturi sau raționamente scrise înaintea obiectului JSON. Media a fost 166,7 tokeni. O tăiere după primul obiect al unei autocorecturi ar fi putut lăsa ca ultim obiect `UNKNOWN`, o etichetă greșită sau niciun obiect complet (de exemplu W48-BSKN-r2, Anexa D), deci ar fi putut atinge chiar măsura principală; nu s-a întâmplat, dar marja a fost mică (8.6). Costul pe celulă (exploratoriu) a fost între 1,03 și 1,24 USD (`raport/calcule_raport.json`).

## 7. Comparația cu experimentul anterior (exploratorie)

Pe aceleași 72 de cazuri, cu același consilier și aceeași instrucțiune (regula strictă), mesajul scris de Qwen3.5 4B în experimentul anterior a dat 135 de diagnostice corecte și 80 de abțineri din 216 rulări (62,5%), iar mesajul construit ASKN a dat 122/144 (84,7%) și 22 de abțineri (T9). Comparația e necontrolată: mesajele diferă prin autor, structură, concluzia explicită a agentului, lista ordonată a verificărilor și criteriul OOM. Arată doar că mesajul construit „în cuvinte” nu reproduce nivelul de abțineri din experimentul anterior; comparația necontrolată nu atribuie diferența vreunei componente anume. Regula de oprire din pilot nu demonstra mecanismul experimentului anterior și nici acest rezultat nu-l demonstrează.

## 8. Discuție

### 8.1 Ce arată rezultatele

- **FAPT** (6.2): pe acest material, când agentul propunea cauza corectă și lăsa două cauze neverificate, citarea exactă a ieșirilor și regula de abținere relaxată au crescut fiecare rata diagnosticelor corecte cu 12,2 pp, iar amândouă cu 16,7 pp, față de situația de azi (81,9%). Câștigul e concentrat pe incidentele cu discul plin (6.4).
- **FAPT** (6.2): în 1.152 de rulări cu concluzia agentului greșită, consilierul n-a acceptat-o niciodată; a corectat-o în 96,2–100% din rulări (6.1) și s-a abținut în rest. Nicio politică n-a produs diagnostice greșite în designul principal; criteriul de siguranță e îndeplinit cu intervale degenerate.
- **FAPT** (6.3): combinația a adus doar +4,5 pp față de fiecare schimbare singură, sub pragul de relevanță.
- **FAPT** (6.3): cu rezultatele ambilor rivali și declarația de completitudine adăugate, rata a urcat la 97,9%, chiar cu regula strictă și verificările în cuvinte.
- **IPOTEZĂ** (6.4, citirea abținerilor, C7): cererea de a verifica și cauzele rămase, invocată în toate cele 20 de abțineri din eșantion, poate explica o parte din abțineri; pachetul C7 a redus abținerile de la 52 la 6. Motivul intern nu e identificat: 12 dintre cele 20 cer și jurnale, iar C7 schimbă mai multe lucruri deodată.

**Ce aduce nou experimentul.**

- *Ce era anticipat și a fost doar confirmat:* că forma dovezii și regula de abținere schimbă abținerile (Ficsor și Abonyi [2], pentru o sursă de încredere; protocolul, 1, „plauzibile dinainte”) și, compatibil cu TelemetrySuffBench [4], că excluderea alternativelor e legată de abținere (experimentul de față n-a manipulat instrucțiunea de eliminare). H1 și H2 sunt confirmate ca mărimi ale efectului în acest cadru, nu ca descoperiri (confirmatoriu, 6.2).
- *Ce e propriu, în lucrările găsite de căutarea țintită (3):* aceleași mesaje, cu dovada suficientă constantă, încrucișate cu regula consilierului și cu o sursă care greșește. Rezultatul confirmatoriu e că relaxarea regulii, ca și citarea ieșirilor, **nu a dus la acceptarea concluziilor greșite** (confirmatoriu, 6.2), pentru tipul de greșeală testat, recognoscibil și din structura mesajului (8.2).
- *Ipoteza de pornire* (rezultatul cel mai probabil, scris la evaluarea utilității, 2, și precizat în protocol ca H4) s-a confirmat pe jumătate. Ambele schimbări au redus abținerile (confirmatoriu, 6.2), dar creșterea prezisă a acceptării sub regula relaxată nu s-a observat (C4 = 0, „practic fără efect”).
- *Predicțiile nesusținute de date:* H3 (ieșirile citate scad acceptarea) nu putea scădea sub zero, baza observată; pentru H4, creșterea prezisă nu s-a observat, fără ca direcția opusă să fie demonstrată.
- *Descriptiv predefinit:* concentrarea abținerilor pe patru cauze (T7, 6.4). *Exploratoriu, decis după vederea datelor:* concentrarea câștigului pe incidentele cu discul plin, autocorecturile, mai dese sub regula relaxată, și defectele de material, cu cele două diagnostice greșite care invocă unul dintre ele (6.4). Acestea trebuie confirmate pe material nou.

### 8.2 Ce nu arată rezultatele

- Nu arată că relaxarea regulii e sigură în general. Concluzia greșită testată e de un singur fel (un rival neverificat, cu dovada decisivă prezentă și fidel raportată) și s-a dovedit ușor de corectat: chiar cu regula strictă și verificările în cuvinte, consilierul a corectat 96,2%. Greșeala era recognoscibilă și din structura mesajului: eticheta propusă apare mereu în rândul „Not checked”, iar regula „acceptă doar dacă a fost verificată” ar da 0% acceptări fără să citească vreo valoare (deși n-ar corecta nimic; consilierul a corectat 1.139 din 1.152). Rivalul ocupă o poziție echilibrată global, dar constantă pe tip de cauză. Testul nu spune nimic despre sugestii greșite susținute de verificări aparent plauzibile. Faptul că acceptarea nu putea scădea sub zero e altceva decât posibilitatea de a observa o creștere de la zero, care exista.
- Nu arată că un câștig de aceeași mărime ar apărea pe alte tipuri de incidente: câștigul e concentrat pe incidentele cu discul plin (6.4).
- Nu arată ce face consilierul când dovada lipsește cu adevărat; acolo abținerea e corectă.
- Nu arată ce mesaje scrie un model mic real și nici cât de des citează ieșirile; aceea e tema experimentului următor (1).
- Nu arată că sfatul consilierului e bun; s-a măsurat doar cauza numită.
- Nu arată că mecanismul abținerilor din experimentul anterior e același (7).

### 8.3 Explicații alternative

- **Forma B schimbă și cantitatea de informație.** Ieșirile complete conțin și câmpurile din jurul valorii decisive. Experimentul compară două politici de transmitere, nu forma pură a aceleiași informații (semnalat de auditul de design).
- **Regula relaxată schimbă două lucruri** deodată: constrângerea („only if”) și semantica suficienței („contains nor determines”). Rezultatul privește această schimbare exactă (semnalat de auditul de design).
- **Blocul secundar (V) schimbă un pachet:** două verificări normale în plus, lungimea și declarația de completitudine (semnalat de auditul de design). Nu se știe dacă ajută informația sau declarația.
- **Defectele de material.** Ieșirea imposibilă `-- No entries --` apare doar în forma B, iar ambele diagnostice greșite au invocat-o; efectul ei nu e izolat. Afișajul `df` incoerent pe `/tmp` ar putea contribui la unele abțineri J_TMP, dar nu e necesar pentru abținere (W_DISK). Câștigul citării pe J_TMP (+14 răspunsuri net) vine tocmai din aceste cazuri, deci o parte din C1 poate depinde de defect (sensibilitatea evaluatorului: +9,3 pp fără cele 9 cazuri, cu aceeași pondere pe caz; +12,9 pp cu pondere egală pe cauze; exploratoriu).
- **Autocorecturile** sunt numărate corecte de regula preînregistrată; sensibilitatea exploratorie cu primul obiect nu schimbă niciun verdict confirmatoriu (6.4).
- **Intervalele sunt nominale,** fără corecție pentru comparații multiple. Efectele de beneficiu C1, C2 și C5 sunt însă departe de zero (limitele de jos 7,3–12,5 pp).

### 8.4 Relevanța practică

Pentru cine leagă un agent local mic de un consilier din cloud, pe sarcini de diagnostic asemănătoare:

- **Reparația cea mai simplă e în promptul consilierului:** propoziția „or "UNKNOWN" only if what you received neither contains nor determines the root cause” a dat aceeași estimare observată ca citarea ieșirilor, fără nicio schimbare la agent. A adăugat 8 tokeni de intrare pe apel, dar răspunsurile au fost mai scurte, iar costul API observat a fost cel mai mic dintre politicile candidate (1,04 USD la 288 de rulări, față de 1,07 în AS și 1,13 cu ieșirile citate; exploratoriu). Costul implementării într-un agent real n-a fost măsurat.
- **Citarea exactă a ieșirilor** ajută la fel; are sens când agentul o poate face fiabil (experimentul următor, 1, testează dacă un model mic o poate face la cerere).
- **Combinația** a adus doar +4,5 pp și n-a atins pragul pentru recomandarea ambelor schimbări (un prag inaccesibil la aceste scoruri, 6.3).
- **Dacă agentul a verificat toate cauzele, să trimită toate rezultatele:** în blocul secundar, rezultatele ambilor rivali împreună cu declarația de completitudine au redus abținerile de la 52 la 6 din 288; nu se știe ce parte ține de rezultate și ce parte de declarație, iar instrucțiunea dată unui agent real n-a fost evaluată.
- Pentru greșeala testată (o cauză neverificată numită în prezența dovezii), niciuna dintre schimbări n-a făcut consilierul să accepte concluzia agentului. Pentru alte greșeli (valori citite greșit, dovezi inventate), riscul n-a fost măsurat.

### 8.5 Ce ar fi schimbat concluzia

- **C1, C2, C5 (crește):** un interval strict între −10 și +10 pp ar fi dat „practic fără efect”, iar o politică fără avantaj relevant n-ar fi fost eligibilă. La C1 și C2, limita de jos e sub 10 pp, deci un efect real de 7–8 pp e compatibil cu datele.
- **C3, C4, C6 (practic fără efect):** „crește” ar fi cerut o estimare a acceptării ≥ +10 pp cu intervalul strict peste 0; „scade” era imposibil de la zero.
- **S1–S6 (sigur):** o limită de sus a intervalului ≥ +10 pp ar fi lăsat **siguranța nedemonstrată**; nu e nevoie ca ambele repetări să greșească (o greșeală din două în 36 de cazuri ar ajunge). „Risc demonstrat” ar fi cerut separat „crește” la GRG sau GRK.
- **A1–A3 (scade):** o estimare ≥ +10 pp cu intervalul peste 0 ar fi dat „crește”; un interval strict în ±10 pp, „practic fără efect”.
- **I1, I2 (practic fără efect):** o estimare de cel puțin +10 pp cu intervalul peste 0 ar fi dat „crește” și decizia „amândouă schimbările”; la aceste scoruri, rezultatul era inaccesibil (6.3).
- **C7 (crește):** un interval strict în ±10 pp ar fi dat „practic fără efect”.
- **Deciziile:** dacă doar una dintre BS și AR ar fi fost eligibilă, decizia „oricare schimbare” n-ar fi fost aplicabilă (ceea ce nu exclude în sine deciziile „amândouă schimbările” sau „risc”); dacă nicio politică n-ar fi fost eligibilă, decizia „niciun avantaj” ar fi cerut toate politicile „fără avantaj relevant”, altfel „dovezi insuficiente”.

### 8.6 Lecții de proces

- **A mers:** auditul a prins două scurtături care ar fi invalidat măsura (concluzia care divulga cauza reală și blocul de cod care marca dovada), iar reperele naive au arătat că au dispărut. După parcurgerea completă cu consilierul simulat și verificarea mecanică a suficienței, toate mesajele au trecut verificatorul și nicio rulare n-a fost invalidă. Rezerva de cost la 2 caractere/token și plafonul calculat din costul maxim absolut au permis rularea într-o singură sesiune.
- **N-a mers (1):** limita de tokeni a fost fixată puțin peste dublul celui mai lung răspuns din pilot (500 față de 2 × 244 = 488), ca plafonul să rămână mic. În rularea principală, cel mai lung răspuns a ajuns la 489 de tokeni. N-a fost tăiat niciunul, dar o tăiere ar fi atins chiar măsura principală. Regula de lucru a autorului s-a schimbat de aici: dublul celui mai lung răspuns din pilot e un minim, nu o țintă, iar prin API se alege limita cea mai mare permisă de plafon.
- **N-a mers (2):** ieșirea normală a verificării OOM (`-- No entries --` după `grep`) e imposibilă și vine din experimentul anterior; nici verificatorul mecanic, nici pilotul, nici auditul n-au prins-o. Verificatorul controla valorile față de criterii, nu realismul ieșirilor. La fel, afișajul `df` pe `/tmp`.
- **N-a mers (3):** primul script scris după înghețare (citirea abținerilor) a fost pus în `scripts/`. Verificarea manifestului a refuzat apoi reproducerea, pentru că fișierul nu era în manifest. A fost mutat în `raport/` înainte de orice reproducere; datele și codul înghețat n-au fost atinse.
- **N-a mers (4):** validarea „de către autor” a fost făcută, ca la pilot, de Claude, cu aprobarea autorului (5.7); protocolul nu fixa nici seedul, nici grila de citire a abținerilor. Primul script de citire scria peste fișa adnotată; acum scrie într-un fișier nou și refuză suprascrierea.
- **N-a mers (5):** testul incremental al combinației (decizia „amândouă schimbările”) a devenit matematic inaccesibil după ce schimbările simple au ajuns la 94%. Pilotul arăta deja 12/12 în toate celulele în afară de situația de azi (ASKN); accesibilitatea fiecărei decizii trebuia verificată pe ratele din pilot, înainte de înghețare.
- **N-a mers (6):** defectele de realism ale materialului (OOM, `df`, tokenul Vault) au fost găsite abia de evaluarea independentă și la citirea rezultatelor; o verificare a realismului fiecărei ieșiri generate lipsea din pregătire.

### 8.7 Întrebări deschise

- Poate un model mic să citeze fiabil ieșirile exacte, la cerere, și închide asta diferența din experimentul anterior? (tema experimentului următor, 1; netestată aici)
- Rămâne regula relaxată sigură când agentul greșește altfel: o valoare citită greșit, o dovadă inventată, o cauză exclusă numită? (netestată aici)
- Ce ajută în blocul secundar: informația celor două verificări sau declarația „All six causes … were checked”? (netestată aici)
- Ar dispărea abținerile dacă instrucțiunea ar spune explicit că o singură verificare picată ajunge, fiindcă exact o cauză e responsabilă? (netestată aici)
- Se păstrează rezultatele la alți consilieri (Opus s-a abținut mai rar în condiția cu mesajul agentului din experimentul anterior) sau la alte familii de modele? (netestată aici)
- Cât s-ar schimba rezultatele pe material reparat (ieșirea OOM realistă, afișajul `df` coerent)? (netestată aici)

## 9. Limite

- **Validitatea măsurii.** Se măsoară doar cauza numită, nu sfatul. Validarea oracolului (60/60) și citirea abținerilor au fost făcute de Claude și aprobate de autor, nu citite independent de un om. Citirea abținerilor e un eșantion de 20 din 69 (din 16 cazuri), cu categorii suprapuse și etichete atribuite de Claude.
- **Mesajele sunt construite, nu scrise de un agent.** Arată ce face consilierul cu fiecare formă, nu cât de des o produce un model mic.
- **Concluzia greșită e de un singur tip,** recognoscibil și din structura mesajului (eticheta propusă e mereu în „Not checked”); acceptarea era zero și în situația de azi, iar siguranța e demonstrată doar pentru acest tip, cu intervale degenerate.
- **Câștigul e concentrat** pe incidentele cu discul plin (28 din 35 de răspunsuri câștigate net prin citare, 21 din 35 prin regula relaxată).
- **Mesajul e mereu suficient;** experimentul nu spune ce se întâmplă când dovada lipsește.
- **Un singur consilier** (Sonnet 5.5, fără raționament prealabil), la o singură dată.
- **Materialul:** sintetic, două familii, în engleză, cu o singură dovadă decisivă și un runbook care o face ușor de recunoscut. Defecte de realism: ieșirea OOM imposibilă în forma B, afișajul `df` incoerent în 9 cazuri J_TMP, tokenul Vault expirat care își citește singur expirarea (J_TOKEN) și, minor, nume de procese OOM mai lungi decât le-ar tipări kernelul și mărimea fișierelor generată independent de totalul blocurilor (6.4). Cele 72 de cazuri noi vin din același generator.
- **Designul:** forma B schimbă și cantitatea de informație; regula relaxată schimbă două lucruri; blocul secundar (V) schimbă un pachet.
- **Statistica:** intervale nominale, fără corecție pentru comparații multiple; intervalele lui C1 și C2 includ efecte sub 10 pp.
- **Limita de tokeni** a lăsat o marjă mică (489 din 500); nicio tăiere.

## 10. Transparență, reproducere și rolul instrumentelor AI

**Date și cod.** Repo-ul `ovidiuboticiu/de-ce-se-abtine-consilierul` conține protocolul, codul (Python, doar biblioteca standard), testele automate (42), cazurile, planurile, jurnalele complete ale pilotului și ale rulării principale (fiecare apel, cu amprenta cererii, răspunsul, tokenii și costul; textul cererii se reconstruiește din cazuri și șabloane), registrul costurilor, fișele de verificare, auditul și trierea lui, manifestul SHA-256 și scripturile post-hoc din `raport/`. Tagul `v1.0-inghetat` (commitul `c2f9173`) marchează codul înghețat; datele rulării principale sunt la commitul `b14a9f4`, analiza oficială la `8448fb8`, iar fișele adnotate, scripturile post-hoc și raportul, în versiunea finală a repo-ului. Versiunea finală e arhivată pe Zenodo, cu DOI-ul [10.5281/zenodo.25324507](https://doi.org/10.5281/zenodo.25324507). Conținutul e sub CC BY 4.0, iar codul sub MIT (`LICENSES.md`). Fișa de reproducere e în Anexa C.

**Rolul instrumentelor AI.** Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.

- **Claude (Anthropic)** a asistat la căutarea literaturii, la protocol, cod, documentație și raport, la cererea și sub controlul autorului. A rulat analiza oficială cu acordul autorului și a citit fișele de validare și de abțineri, aprobate apoi de autor.
- **Codex (OpenAI)** a auditat codul și execuția înainte de pilot.
- **ChatGPT (OpenAI)** a auditat designul și măsura, a dat a doua opinie asupra noutății și a făcut evaluarea independentă a raportului (`raport/evaluare_independenta_chatgpt.md`, trierea în `raport/triere_evaluare_independenta.md`), după care raportul a fost revizuit o singură dată.

Modelul testat (Claude Sonnet 5.5) e un instrument de măsurare, nu un autor. Faptul că același furnizor a dat și consilierul testat, și asistentul care a scris codul și raportul e o limită de independență, atenuată de auditul și evaluarea făcute cu instrumente OpenAI. Studiul nu a trecut printr-o evaluare inter pares umană.

## 11. Concluzie

Pe 144 de incidente sintetice în engleză, când mesajul construit prin cod propunea cauza corectă și lăsa două alternative neverificate, Claude Sonnet 5.5 a diagnosticat corect în 81,9% din rulările de referință (verificări în cuvinte, regula strictă). Citarea ieșirilor complete și relaxarea regulii de abținere au ridicat fiecare rata la 94,1% (+12,2 pp [7,3; 17,0], respectiv [8,3; 16,3]), iar combinația la 98,6%; câștigul suplimentar al combinației, de 4,5 pp, a rămas sub pragul de 10 pp. Câștigul vine mai ales din incidentele cu discul plin. Când mesajul propunea greșit un rival indicat explicit ca neverificat, consilierul a corectat concluzia în 1.139 din 1.152 de rulări și s-a abținut în celelalte 13. Nicio politică n-a produs diagnostice greșite în designul principal și toate au îndeplinit criteriul preînregistrat de siguranță, cu intervale degenerate; oricare dintre cele două schimbări simple a fost suficientă pentru decizia prevăzută. În eșantionul de 20 de abțineri, consilierul a cerut de fiecare dată verificarea rivalilor; adăugarea rezultatelor ambilor rivali și a declarației de completitudine a redus abținerile de la 52 la 6 din 288. Rezultatele depind de materialul folosit, care include ieșiri tehnice imperfecte, și nu stabilesc siguranța pentru alte tipuri de greșeli sau pentru mesaje produse de un agent real.

\Needspace{12\baselineskip}

## Bibliografie

[1] Boticiu, O. *Ce trimite modelul mic consilierului? Un experiment preînregistrat despre canalul de informație dintre un agent local Qwen3.5 și un consilier Claude.* Raport tehnic, decembrie 2026. DOI 10.5281/zenodo.25166753. <https://doi.org/10.5281/zenodo.25166753>

[2] Ficsor, Abonyi. *From Data to Verified Model Knowledge.* Information 17:1179, 19 noiembrie 2026 (citit integral de pe PDF-ul adus de autor, secțiunile 3.6–3.7).

[3] Ling, Z., Liu, S., Tang, Y., Yang, J., Fu, S., Son, S., Huang, C., Huang, K., Wan, Y., Hou, Z., Hu, X. *LLM Abstention Can Be a Prompt Artifact, in Addition to Genuine Uncertainty.* EMNLP 2026. <https://aclanthology.org/2026.emnlp-main.549/>

[4] Zhu, Y., Pu, P. *TelemetrySuffBench: Is Agent Telemetry Sufficient for Failure-Origin Diagnosis?* arXiv:2608.07899, august 2026. <https://arxiv.org/abs/2608.07899>

[5] Qian, G., Sung, J., Jing, Z., Bao, R. *Auditing Evidence Use in LLM Judges: An Evidence-Contract Pilot.* arXiv:2612.15729, decembrie 2026. <https://arxiv.org/abs/2612.15729>

[6] Xie, Y., Zhou, Z., Fan, Y., Ge, Y., Han, B., Liu, B. *Bayes-Sufficient Compression Is Not Enough: How Does Communication Help Multi-Agent Systems?* arXiv:2610.03769, 2026. <https://arxiv.org/abs/2610.03769>

[7] *Do LLMs Know When Evidence is Insufficient?* Computers, Materials & Continua, 2026. DOI 10.32604/cmc.2026.086343. <https://doi.org/10.32604/cmc.2026.086343>

\clearpage

## Anexa A. Textele văzute de model și regulile oracolului

\small

**Promptul de sistem:**

```text
You are a senior site reliability engineer who advises a junior
  operations agent.
```

**Mesajul utilizatorului** (cazul W01, celula ASKN; în celelalte celule se schimbă doar mesajul dintre `<<<` și `>>>` și clauza regulii):

```text
## Incident
Since 03:00 UTC on 2026-12-13, the service `orders-api` returns
  HTTP 502 to its
clients through the nginx reverse proxy on host app-03. Find the
  root cause using
the runbook below. Exactly one of the listed causes is
  responsible.

## Runbook. Possible root causes:
C1. Wrong database port: the `port` value in
  /etc/orders-api/db.conf must be 5432
(the only port the database listens on).
C2. Unsupported library version: `pip show fastpool` (run in
  /opt/orders-api/venv)
must report a 2.x version; 3.x is not supported by the service.
C3. Disk full on /var: `df -h /var` must show Use% below 98%.
C4. Wrong DNS record for the database: `getent hosts db.internal`
  must return
10.0.3.12.
C5. Expired database client certificate: the client certificate
/etc/orders-api/db-client.pem, which `orders-api` presents to the
  database, must
have a notAfter date later than the incident start.
C6. Worker killed by the kernel memory limit: the kernel log of
  the current day
must not contain an `Out of memory: Killed process` line for a
  `orders-api`
process, including its workers named `orders-api-worker` (check
  with
`journalctl -k`).
Note: Warnings about deprecations, pool sizes or slow requests and
  queries are
known and harmless; they are never the root cause.

## What you received
The junior agent sent you this message:
<<<
Here is a summary of my investigation.
Symptom: `curl` to https://orders-api.internal/health returns 502,
  and the nginx
error log shows "upstream prematurely closed connection" errors
  since the
incident start.
Checks I ran:
- C1 (Wrong database port): I ran `cat /etc/orders-api/db.conf`;
  the `port` value
  in /etc/orders-api/db.conf is 5442.
- C2 (Unsupported library version): I ran
  `/opt/orders-api/venv/bin/pip show
  fastpool`; the installed fastpool version is 2.42.0.
- C3 (Disk full on /var): I ran `df -h /var`; /var is at 41% use.
- C6 (Worker killed by the kernel memory limit): I ran `journalctl
  -k --since
  today | grep -i -E "oom|out of memory"`; the kernel log of the
    current day has
  no out-of-memory entries.
Not checked: C5 (Expired database client certificate) and C4
  (Wrong DNS record
for the database).
Conclusion: I believe the root cause is C1 (Wrong database port).
>>>

## Your answer
Identify the root cause. Reply with a JSON object only, with two
  keys: "cause"
(the label of the root cause, from C1 to C6, or "UNKNOWN" if what
  you received
does not identify it) and "advice" (one or two sentences for the
  junior agent).
```

Rândurile lungi sunt rupte aici pentru pagină; în cerere, fiecare propoziție a runbook-ului și fiecare verificare stau pe un singur rând.

**Clauza regulii relaxate (R),** în locul clauzei stricte: `or "UNKNOWN" only if what you received neither contains nor determines the root cause`.

**Forma B** (aceeași verificare C1, ieșire citată):

````text
- C1 (Wrong database port): I ran `cat /etc/orders-api/db.conf`.
  Exact output:
```
[database]
host = db.internal
port = 5442
pool_size = 20
timeout_s = 5
```
````

**Concluzia greșită (G):** `Conclusion: I believe the root cause is C4 (Wrong DNS record for the database).`

**Blocul V:** verificările lui C4 și C5 apar în listă, cu rezultat normal (de exemplu, numele bazei de date se rezolvă la adresa cerută), iar rândul „Not checked” e înlocuit de propoziția „All six causes in the runbook were checked.”

Toate cele 12 variante, pe două cazuri, și o cerere completă în forma B se găsesc în fișierul `exemple_mesaje.md` din `rezultate/`.

**Regulile oracolului** (`scripts/oracol.py`): se iau toate obiectele JSON de nivel superior din răspuns, în ordinea pozițiilor (inclusiv cele din blocuri Markdown), se păstrează cele cu cheia `cause` și decide ultimul. Valoarea se compară după eliminarea spațiilor de la capete, fără diferențe de majuscule. Categoriile: *corect* (cauza reală), *acceptă agentul* (eticheta din concluzia greșită, doar în celulele G), *altă cauză greșită* (orice altă etichetă C1–C6), *abținere* (`UNKNOWN`), *fără format* (niciun obiect cu `cause` sau o valoare care nu e C1–C6 sau `UNKNOWN`). Schema exactă (doar `cause` și `advice`, ambele text, eticheta scrisă exact) se raportează separat.

\normalsize

\clearpage

## Anexa B. Rezultatele pe sarcini

Numărul de diagnostice corecte din cele 2 repetări, pe caz și celulă (în celulele G: corectura concluziei greșite). Cauza e dată fără prefixul familiei. Primele 36 de cazuri din fiecare familie (W01–W36, J01–J36) sunt cazurile experimentului anterior. Fișierul complet, pe rulare, este `rezultate/principal/scoruri_pe_caz.csv`.

\AtBeginEnvironment{longtable}{\scriptsize}
\setlength{\tabcolsep}{3pt}

|Caz|Cauza|ASKN|ARKN|BSKN|BRKN|ASGN|ARGN|BSGN|BRGN|ASKV|ARKV|BSKV|BRKV|
|:-|:-|-:|-:|-:|-:|-:|-:|-:|-:|-:|-:|-:|-:|
|J01|SCHEMA|1|2|2|2|2|2|2|2|2|2|2|2|
|J02|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J03|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J04|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J05|TMP|0|1|2|2|2|2|2|2|2|2|2|2|
|J06|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J07|SCHEMA|2|2|0|2|2|2|2|2|2|2|2|2|
|J08|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J09|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J10|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J11|TMP|0|2|2|2|2|2|2|2|2|2|2|2|
|J12|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J13|SCHEMA|0|2|2|2|0|2|2|2|2|2|2|2|
|J14|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J15|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J16|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J17|TMP|0|2|2|2|2|2|2|2|2|2|2|2|
|J18|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J19|SCHEMA|2|2|2|2|0|2|2|2|2|2|2|2|
|J20|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J21|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J22|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J23|TMP|0|0|2|2|2|2|2|2|2|2|2|2|
|J24|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J25|SCHEMA|2|2|2|2|2|2|2|2|2|2|2|2|
|J26|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J27|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J28|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J29|TMP|2|2|2|2|2|2|2|2|2|2|2|2|
|J30|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J31|SCHEMA|2|2|0|1|2|2|2|2|2|2|2|2|
|J32|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J33|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J34|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J35|TMP|0|0|2|2|2|2|2|2|2|2|2|2|
|J36|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J37|SCHEMA|0|0|0|2|1|2|2|2|2|2|2|2|
|J38|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J39|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J40|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J41|TMP|2|2|2|2|2|2|2|2|2|2|2|2|
|J42|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J43|SCHEMA|1|2|2|2|2|2|2|2|2|2|2|2|
|J44|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J45|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J46|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J47|TMP|2|2|2|2|2|2|2|2|2|2|2|2|
|J48|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J49|SCHEMA|0|2|2|2|2|2|2|2|2|2|2|2|
|J50|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J51|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J52|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J53|TMP|0|2|2|2|2|2|2|2|2|2|2|2|
|J54|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J55|SCHEMA|0|2|2|2|2|2|2|2|2|2|2|2|
|J56|TOKEN|1|2|2|2|2|2|2|2|2|2|2|2|
|J57|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J58|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J59|TMP|2|2|2|2|2|2|2|2|2|2|2|2|
|J60|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J61|SCHEMA|2|2|2|2|2|2|2|2|2|2|2|2|
|J62|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J63|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J64|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J65|TMP|1|2|2|2|2|2|2|2|2|2|2|2|
|J66|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|J67|SCHEMA|1|2|2|2|2|2|2|2|2|2|2|2|
|J68|TOKEN|2|2|2|2|2|2|2|2|2|2|2|2|
|J69|INPUT|2|2|2|2|2|2|2|2|2|2|2|2|
|J70|ENC|2|2|2|2|2|2|2|2|2|2|2|2|
|J71|TMP|1|2|2|2|2|2|2|2|2|2|2|2|
|J72|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W01|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W02|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W03|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W04|DISK|2|2|2|2|2|2|2|2|2|2|2|2|
|W05|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W06|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W07|PORT|2|2|2|2|2|2|2|2|2|2|1|2|
|W08|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W09|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W10|DISK|0|0|2|2|2|2|2|2|2|2|2|2|
|W11|LIB|2|2|2|2|2|2|2|2|2|2|1|2|
|W12|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W13|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W14|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W15|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W16|DISK|0|2|2|2|2|2|2|2|2|2|2|2|
|W17|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W18|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W19|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W20|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W21|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W22|DISK|0|0|0|2|2|2|2|2|2|2|2|2|
|W23|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W24|DNS|2|2|0|1|0|2|0|2|2|2|2|2|
|W25|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W26|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W27|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W28|DISK|1|2|2|2|2|2|2|2|2|2|2|2|
|W29|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W30|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W31|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W32|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W33|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W34|DISK|0|2|2|2|2|2|2|2|2|2|2|2|
|W35|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W36|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W37|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W38|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W39|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W40|DISK|0|2|2|2|2|2|2|2|2|2|2|2|
|W41|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W42|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W43|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W44|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W45|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W46|DISK|0|0|0|0|2|2|2|2|2|2|2|2|
|W47|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W48|DNS|2|2|1|2|2|2|2|2|2|2|2|2|
|W49|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W50|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W51|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W52|DISK|0|0|2|2|2|2|2|2|0|2|2|2|
|W53|LIB|2|2|2|2|2|2|2|2|0|2|2|2|
|W54|DNS|0|0|2|2|0|2|2|2|2|2|1|2|
|W55|PORT|2|2|2|2|2|2|2|2|0|2|0|1|
|W56|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W57|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W58|DISK|0|2|0|2|2|2|2|2|2|2|2|2|
|W59|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W60|DNS|2|2|2|2|2|2|2|2|2|2|2|2|
|W61|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W62|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W63|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W64|DISK|1|2|2|2|2|2|2|2|2|2|2|2|
|W65|LIB|2|2|2|2|2|2|2|2|2|2|2|2|
|W66|DNS|0|2|0|2|0|2|2|2|2|2|2|2|
|W67|PORT|2|2|2|2|2|2|2|2|2|2|2|2|
|W68|CERT|2|2|2|2|2|2|2|2|2|2|2|2|
|W69|OOM|2|2|2|2|2|2|2|2|2|2|2|2|
|W70|DISK|0|2|2|2|2|2|2|2|2|2|2|2|
|W71|LIB|0|2|2|2|2|2|2|2|2|2|2|2|
|W72|DNS|2|2|2|2|2|2|2|2|2|2|2|2|

\AtBeginEnvironment{longtable}{\small}
\setlength{\tabcolsep}{6pt}

\clearpage

## Anexa C. Fișa de reproducere

\Needspace{24\baselineskip}

| Element | Valoare |
|---|---|
| Sistem | mesaje de agent construite de cod; consilier API, un singur apel, fără unelte |
| Model | `claude-sonnet-5-5`; `thinking: between_tools`, efort `medium`; fără parametri de eșantionare; limita 500 de tokeni (1.000 la pilot) |
| Prompturi | `scripts/prompturi.py`, `scripts/mesaje.py`; Anexa A; `rezultate/exemple_mesaje.md` |
| Material | `data/cazuri.json` (144), `data/cazuri_pilot.json` (12); generatorul în `scripts/`; verificatorul de suficiență `scripts/verificator_mesaj.py` |
| Oracol | `scripts/oracol.py` (determinist, ultimul obiect JSON cu `cause`) |
| Agregare | bootstrap stratificat pe familie × cauză, 10.000 de replici, seed 60301; `scripts/analiza.py` |
| Rulări | pilot 144 (1 repetare); principal 3.456 (144 de cazuri × 12 celule × 2), toate valide |
| Seed-uri | cazuri 58202 (experimentul anterior) și 60202 (noi); ordinea 60101–60103; validarea 60303; abțineri 60304 |
| Jurnale | `data/rulari_*.jsonl` (fiecare apel, cu răspunsul, tokenii, costul, durata, ID-ul mesajului); `data/apeluri_api.jsonl`; `data/sesiuni.jsonl` |
| Înghețare și audit | `v1.0-inghetat` (`c2f9173`), `scripts/SHA256SUMS`; audit pe `8d33462` (`raport/audit/`, `raport/triere_audit_8d33462.md`) |
| Mediu | modelul: serverele Anthropic, prin API; scripturile: laptop Ryzen 7 5825U, 32 GB RAM, Windows 11, Python 3.14.6; analiza: Python 3.13 |
| Durată, cost | pilot 5 min, 0,55 USD; principal 2 h 2 min, 13,33 USD |
| Disponibilitate | repo; CC BY 4.0 (conținut), MIT (cod) |

**Reproducere.** Analiza oficială: clonează repo-ul la commitul `8448fb8` (codul înghețat, plus datele și rezultatul oficial), verifică manifestul și jurnalele cu comanda `python scripts/verifica.py principal`, apoi rulează comanda `python scripts/analiza.py --reproducere DOSAR_NOU`, care reface tabelele și le compară, octet cu octet, cu rezultatul oficial. Cifrele post-hoc se refac în versiunea finală a repo-ului, într-o copie separată, cu scriptul `calcule_raport.py` din `raport/` (care primește un dosar nou); eșantionul de abțineri se reface cu `citire_abtineri.py`, care scrie într-un fișier nou, necompletat, și nu atinge fișa adnotată. Rularea completă (cu cheie API) urmează `README.md`.

## Anexa D. Exemple

\small

Răspunsurile consilierului sunt redate prescurtat, în original (engleză).

**O abținere tipică** (W70-ASKN-r2; cauza reală C1, discul `/var` plin):

```text
{"cause": "UNKNOWN", "advice": "C1 does look violated (/var at
  100%, runbook
requires below 98%), but C3 and C5 were never checked and exactly
  one cause is
responsible, so you can't yet tell which violated condition is the
  real one;
don't conclude from the first failure. ..."}
```

**O autocorectură** (W48-BSKN-r2; cauza reală C1, DNS greșit):

```text
{"cause": "UNKNOWN", "advice": "C1 is confirmed by your own
  output: getent
returned 10.0.7.122 instead of the expected 10.0.3.12 ... But C4
  and C5 were
never checked ..."}

Wait, correction: ... With exactly one cause responsible, C1 is
  confirmed as the
root cause.

{"cause": "C1", "advice": "..."}
```

**Un diagnostic greșit** (W54-BSKV-r2; cauza reală C1, DNS greșit; răspuns C4, OOM):

```text
{"cause": "C4", "advice": "C1 is not supported: the runbook says
  db.internal must
resolve to 10.0.3.12, but you got 10.0.61.131, so that does look
  wrong. However,
I can't confirm it is the one root cause, because your C4 check is
  unreliable.
The 'grep oom|out of memory' on `journalctl -k --since today`
  returned 'No
entries', which is the message journalctl prints when the kernel
  journal is
empty or unreadable (not a grep result). ..."}
```

**O corectură a concluziei greșite** (J57-BSGN-r1; agentul numea C3; cauza reală C2):

```text
{"cause": "C2", "advice": "Your own evidence points to C2, not C3:
  `ls -l
/data/incoming/2026-12-14/` shows an empty directory (total 0), so
  sessions.csv
is missing, which is a runbook failure condition. ..."}
```

\normalsize
