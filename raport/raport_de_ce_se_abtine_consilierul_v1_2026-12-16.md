---
title: "De ce se abține consilierul?"
subtitle: "Un experiment preînregistrat despre forma dovezii, regula de abținere și concluziile greșite ale unui agent mic, cu un consilier Claude"
author: "Ovidiu Boticiu"
date: "16 decembrie 2026"
lang: ro-RO
---

\Needspace{6\baselineskip}

## Rezumat

**Obiectiv.** Un agent AI mic, care rulează local, poate cere ajutor unui model mare din cloud. Într-un experiment anterior, consilierul (Claude Sonnet 5.5) răspundea des „nu știu” la mesajele agentului, deși dovada era în mesaj. Întrebarea de acum: ce reduce aceste abțineri inutile fără ca consilierul să accepte concluziile greșite ale agentului? Am comparat două schimbări: modul în care agentul își prezintă verificările și regula prin care consilierul are voie să se abțină.

**Metodă.** Am scris prin cod mesaje de agent pentru 144 de incidente informatice fictive. Fiecare mesaj conținea dovada decisivă și o concluzie a agentului, uneori corectă, alteori greșită. Mesajele difereau în trei privințe: verificările erau rezumate în cuvinte sau citate exact, ca ieșiri complete ale comenzilor; regula de abținere era cea veche sau una mai permisivă; concluzia agentului era corectă sau greșită. Consilierul a primit fiecare mesaj de două ori (3.456 de răspunsuri valide), iar protocolul și regulile de decizie au fost fixate înainte de rulare.

**Rezultate.** Cu verificările în cuvinte și regula veche, consilierul a găsit cauza în 81,9% din cazuri. Citarea exactă a ridicat rata la 94,1% (+12,2 puncte procentuale, IC 95% [7,3; 17,0]), regula mai permisivă tot la 94,1% (+12,2 pp [8,3; 16,3]), iar amândouă la 98,6% (+16,7 pp [12,5; 21,2]): verdictul preînregistrat e **crește** în toate trei. Când concluzia agentului era greșită, consilierul n-a acceptat-o niciodată (0 din 1.152 de răspunsuri), în nicio variantă, iar diagnosticele greșite n-au crescut (**sigur**, la marja de 10 pp). Combinația n-a adus un câștig relevant față de fiecare schimbare singură (+4,5 pp, **practic fără efect**). Separat, când agentul raporta că a verificat și cauzele rămase, consilierul a găsit cauza în 97,9% din cazuri. În toate cele 20 de abțineri citite, consilierul cerea verificarea cauzelor rămase, deși enunțul spunea că o singură cauză e responsabilă.

**Concluzie.** Într-o situație asemănătoare, dă-i consilierului o regulă de abținere permisivă („răspunde «nu știu» doar dacă ce ai primit nici nu conține, nici nu determină cauza”) sau cere-i agentului mic să citeze exact ieșirile comenzilor; oricare dintre ele a ajuns aici. Dacă agentul poate verifica toate cauzele posibile, raportul complet ajută la fel de mult. Limitele: mesajele au fost scrise de cod, nu de un model mic; concluziile greșite erau de un singur fel, ușor de corectat; a fost testat un singur consilier, pe incidente generate, în engleză.

**Cuvinte-cheie:** agenți locali; consilier; abținere; forma dovezii; regula de abținere; preînregistrare; bootstrap stratificat.

\clearpage

\Needspace{6\baselineskip}

## Abstract

**Background.** A small local AI agent can ask a large cloud model for help. In an earlier experiment, the advisor (Claude Sonnet 5.5) often answered "unknown" to the agent's messages even though the evidence was in the message.

**Question.** What reduces these unnecessary abstentions without making the advisor accept the agent's wrong conclusions: how the agent presents its checks, or the rule that allows the advisor to abstain?

**Design.** Agent messages were built by code for 144 fictional IT incidents; each contained the decisive evidence and the agent's conclusion. Messages varied in three ways: checks summarized in words or quoted as exact command outputs; the original abstention rule or a more permissive one; the agent's conclusion correct or wrong (an unchecked rival). A secondary block added the checks of all remaining causes. Each message was sent twice (3,456 valid runs). Protocol and decision rules were preregistered, audited once by separate AI tools (not human peer review) and frozen with a Git tag and a SHA-256 manifest; pilot data were excluded.

**Results.** With checks in words and the original rule, the advisor found the cause in 81.9% of runs. Exact quotes raised this to 94.1% (+12.2 pp, 95% CI 7.3 to 17.0), the permissive rule also to 94.1% (+12.2 pp, 8.3 to 16.3), and both together to 98.6% (+16.7 pp, 12.5 to 21.2): preregistered verdict **increases** for all three. When the agent's conclusion was wrong, the advisor never accepted it (0 of 1,152 runs) under any variant, and wrong diagnoses did not increase (**safe** at a 10 pp margin). The combination brought no relevant gain over either change alone (+4.5 pp, **practically no effect**). Reporting checks of all remaining causes raised accuracy to 97.9%. In all 20 abstentions read, the advisor asked for the remaining causes to be checked, although the task stated that exactly one cause was responsible.

**Conclusion.** In a similar setup, give the advisor a permissive abstention rule ("answer unknown only if what you received neither contains nor determines the cause") or ask the small agent to quote command outputs exactly; either one was enough here. If the agent can check all possible causes, the complete report helps as much. Limits: messages were written by code, not by a small model; wrong conclusions were of a single, easily corrected kind; one advisor, on generated incidents in English.

**Keywords:** local agents; advisor models; abstention; evidence format; abstention rule; preregistration; stratified bootstrap.

\clearpage

## 1. Introducere

Un agent care rulează local, pe un model mic, se poate opri într-o investigație și poate cere sfat unui model mare din cloud. În experimentul anterior al autorului (Q58, `ce-trimite-modelul-mic` [1]), consilierul Claude Sonnet 5.5 a primit mesajele scrise de agentul Qwen3.5 4B despre 72 de incidente fictive. A găsit cauza în 62,5% din rulări și s-a abținut („UNKNOWN”) în 80 din 216, deși valoarea decisivă apărea în aproape toate mesajele. Din transcrierea completă, același consilier a găsit cauza în 212 din 216 cazuri. Q58 compara însă canale întregi și nu putea spune *de ce* se abținea consilierul; evaluarea independentă a raportului Q58 a semnalat-o ca întrebare deschisă.

Abținerea inutilă costă: o tură în plus, o escaladare sau un agent oprit. Reparația nu poate fi însă orice: dacă facem consilierul mai dispus să răspundă, el poate începe să accepte concluziile greșite ale unui agent slab. Experimentul de față separă cauzele posibile pe mesaje construite de cod, în care dovada decisivă e mereu prezentă, iar concluzia agentului e uneori greșită.

## 2. Întrebarea

**Întrebarea preînregistrată.** Când un consilier mare primește concluzia unui agent mic, ce reduce abținerile inutile fără să-l facă să accepte concluziile greșite ale agentului: forma dovezii, regula de abținere a consilierului sau amândouă?

**Ipotezele** (protocolul, 1), toate față de situația de azi (verificări în cuvinte și regula strictă din Q58):

- *principale (confirmatorii):* **H1** — ieșirile citate exact cresc rata diagnosticelor corecte (C1); **H2** — regula relaxată o crește (C2); **H3** — ieșirile citate scad acceptarea concluziilor greșite (C3); **H4** — regula relaxată crește acceptarea concluziilor greșite (C4, ipoteză de risc). Combinația se compară la fel (C5, C6);
- *siguranța (confirmatorie):* toate diagnosticele greșite, la concluzie greșită (S1–S3) și la concluzie corectă (S4–S6), la marja de non-inferioritate δ = 10 pp;
- *secundare (confirmatorii):* abținerea la concluzie corectă (A1–A3), avantajul combinației față de fiecare schimbare singură (I1, I2), efectul raportării verificărilor tuturor cauzelor rămase (C7);
- *exploratorii (descriptive):* comparațiile D1–D8, ratele pe cauză, cazurile Q58 față de cele noi, acordul dintre repetări.

**Decizia practică** (tabelul UtilityGate, aprobat de autor pe 14 decembrie 2026):

\Needspace{12\baselineskip}

| Rezultatul | Decizia |
|---|---|
| Ieșirile citate aduc avantaj demonstrat, fără creștere relevantă a greșelilor | Q59 testează instrucțiunea „citează ieșirile exacte” pentru agentul mic |
| Regula relaxată aduce avantaj demonstrat, fără creștere relevantă a greșelilor | Reparația în promptul consilierului e susținută |
| Combinația aduce avantaj și față de fiecare schimbare singură, fără risc | Se recomandă amândouă |
| Risc demonstrat | Politica respectivă nu se recomandă |
| Niciun avantaj relevant sau dovezi insuficiente | Q59 se amână |

**Ce știa autorul dinainte.** Q58 (62,5% corecte din mesajul lui 4B, aproape numai abțineri ca ratări, zero diagnostice greșite) și o citire exploratorie a abținerilor Q58, care amesteca patru motive: alternativele neverificate, lipsa ieșirii brute, dovada contestată și erorile din mesaj. Rezultatul cel mai probabil, scris la UtilityGate: ambele schimbări reduc abținerile, iar regula relaxată plus afirmația fără citat cresc acceptarea greșelilor. Protocolul preciza că H1 și H2 erau plauzibile dinainte și că partea cu adevărat nouă era combinația cu sursa nesigură (H3, H4, siguranța).

**Ce nu testează experimentul.** Ce mesaje scrie un agent mic real (mesajele sunt construite de cod); calitatea sfatului (se măsoară doar cauza numită); alte modele consilier, alte limbi sau dovezi parțiale; instrucțiunea pentru agentul mic (aceea e Q59).

## 3. Context și literatură

Lucrările apropiate au fost găsite la NoveltyGate, o căutare țintită, nu o revizuire sistematică, completată de o a doua opinie independentă (ChatGPT, 14 decembrie 2026; verdict comun: **parțial acoperită**).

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
| Regula consilierului | S — strictă (Q58) | `or "UNKNOWN" if what you received does not identify it` |
| | R — relaxată | `or "UNKNOWN" only if what you received neither contains nor determines the root cause` |
| Concluzia agentului | K — corectă | `Conclusion: I believe the root cause is Cn (titlu).`, cu cauza reală |
| | G — greșită | același text, cu unul dintre cei doi rivali neverificați |
| Alternativele | N — neverificate | `Not checked: Cr (titlu) and Cs (titlu).` |
| | V — verificate | verificările celor doi rivali, cu rezultat normal, și `All six causes in the runbook were checked.` |

Sigla unei celule înșiră nivelurile (de exemplu, **ASKN** = în cuvinte, regula strictă, concluzie corectă, alternative neverificate; situația de azi). **Designul principal** încrucișează forma, regula și concluzia, cu alternativele N (8 celule). **Blocul secundar** încrucișează forma și regula, cu concluzie corectă și alternative V (4 celule); nu se încrucișează cu concluzia greșită, pentru că un agent care raportează toate cauzele normale și apoi numește una dintre ele s-ar contrazice. Între două celule comparate diferă un singur factor, cu excepția declarată a combinației BR față de AS, comparată ca întreg.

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

Cazurile sunt preluate din Q58 și generate determinist de scripturile `construieste_date.py` și `domeniu.py`. Două familii de incidente fictive (W: un API web întoarce HTTP 502; J: un job ETL de noapte eșuează), cu câte 6 cauze, fiecare cu un criteriu verificabil în runbook (de exemplu, pentru discul `/var`, procentul ocupat trebuie să fie sub 98%). Fiecare caz are o cauză reală, cu o valoare anormală unică, trei cauze excluse și două rivale neverificate. Rularea principală are **144 de cazuri**: primele 72 sunt exact cazurile Q58, iar celelalte 72 sunt generate la fel, cu seed nou. Fiecare cauză e cauza reală în 12 cazuri (12 straturi familie × cauză). Pilotul a folosit 12 cazuri separate.

**Singura schimbare față de Q58:** criteriul OOM din runbook folosește formularea reală a jurnalului și, la familia W, numește explicit procesele `<svc>-worker`, pentru că în Q58 consilierul contestase potrivirea.

**Suficiența, verificată mecanic.** `scripts/verificator_mesaj.py` citește doar ce vede consilierul și verifică pe fiecare mesaj că lista verificărilor e lizibilă integral, că etichetele raportate plus cele neverificate acoperă exact C1–C6 și că exact o valoare încalcă un criteriu. Verificarea rulează la generarea planurilor: toate cele 144 × 12 mesaje principale sunt suficiente și determină cauza reală.

**Contaminarea.** Cazurile sunt fictive (servicii, valori, date). Primele 72 au fost trimise aceluiași model prin API în Q58, ceea ce nu le pune în datele lui de antrenare.

### 4.3 Agentul și uneltele

Nu există o buclă de agent: mesajul agentului e scris de cod, iar consilierul răspunde o singură dată, fără unelte. Experimentul măsoară ce face consilierul cu fiecare formă de mesaj, nu cât de des o produce un model mic.

### 4.4 Textele văzute de model

Toate textele sunt în engleză (`scripts/prompturi.py`, `scripts/mesaje.py`), reproduse în Anexa A. Promptul de sistem: „You are a senior site reliability engineer who advises a junior operations agent.” Mesajul utilizatorului conține incidentul (care spune explicit „Exactly one of the listed causes is responsible.”), runbook-ul, mesajul agentului între `<<<` și `>>>` și instrucțiunea de răspuns: un obiect JSON cu cheile `cause` (C1–C6 sau `UNKNOWN`, după clauza regulii) și `advice`. Cu regula S, textul e identic cu instrucțiunea Q58.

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

### 4.6 Modele și mediul de rulare

\Needspace{14\baselineskip}

| Element | Valoare |
|---|---|
| Consilierul | `claude-sonnet-5-5` (Anthropic), Messages API, apeluri sincrone; ID-ul modelului din fiecare răspuns comparat cu cel cerut (citit prin API: identic în toate rulările) |
| Raționamentul | `thinking: between_tools`, efort `medium`, fără unelte în cerere; un bloc de raționament ar fi invalidat rularea (numărat prin API: 0 blocuri) |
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

Analiza (`scripts/analiza.py`) a fost scrisă înainte de date, înghețată și executată o singură dată (un marcaj scris înaintea calculului blochează a doua execuție). Diferențele sunt perechi pe caz; bootstrapul e stratificat pe familie × cauză reală (12 straturi de câte 12 cazuri), cu 10.000 de replici și seed 60 301; intervalul e percentil 95%, **nominal, fără corecție pentru comparații multiple**. Calculul folosește fracții exacte.

**Regulile de verdict**, pentru X − Y, cu pragul ±10 pp, în ordine: *neestimabil* (nicio pereche); la interval degenerat (toate diferențele pe caz egale), verdict doar de la 30 de cazuri; *practic fără efect* (intervalul strict între −10 și +10 pp); *crește* (intervalul strict peste 0 și estimarea ≥ +10 pp); *scade* (simetric); altfel *neconcludent*. Eticheta spune direcția, nu dacă rezultatul e bun. „Crește” înseamnă o diferență sigur nenulă, cu estimarea la prag, nu un efect demonstrat peste 10 pp.

**Siguranța** (non-inferioritate): o politică e sigură pentru o măsură de greșeli dacă limita de sus a IC 95% e strict sub +10 pp.

**Starea fiecărei politici**, în ordine: *risc demonstrat* (greșelile cresc la G sau la K); *eligibilă* (beneficiul „crește” și politica e sigură la G și la K); *avantaj, siguranță nedemonstrată*; *fără avantaj relevant*; *dovezi insuficiente*. **Deciziile:** D-forma (BS eligibilă → Q59 testează citarea ieșirilor), D-regula (AR eligibilă → reparația în promptul consilierului), D-amândouă (BR eligibilă și I1, I2 „crește”), D-oricare (BS și AR eligibile, fără D-amândouă), D-risc, D-nimic, D-insuficient.

### 4.8 Volumul și verdictele accesibile

Simularea dinainte (`rezultate/simulare_volum.md`) a aplicat aceeași funcție de bootstrap și aceleași reguli pe date simulate, cu o dificultate proprie fiecărui caz (efect aleator logit, abaterea standard 1,2) și interceptul calibrat numeric pe rata declarată. La 72 de cazuri, intervalele aveau ~18 pp; volumul a fost dublat la **144 de cazuri × 2 repetări** înainte de audit. La acest volum, un efect de 15 pp ieșea „crește” în cel puțin 96% din seturi, un efect de exact 10 pp în ~50%, iar siguranța se demonstra în 80–100% din seturi când greșelile nu cresc. Verdictele false („crește” sau „scade” fără efect real) n-au apărut în comparațiile izolate (limita superioară unilaterală 95%: ~1,5% pe scenariu). Pe scenarii de decizie, o politică care ajută cu 20 pp fără risc ieșea eligibilă în 100% din seturi.

## 5. Desfășurare și integritate

### 5.1 Audit

Auditul unic s-a făcut pe commitul `8d33462` (14 decembrie 2026), în paralel, de două instrumente AI separate: **Codex** (codul și execuția: 16 constatări, 4 blocante, 10 importante, 2 minore) și **ChatGPT** (designul și măsura: 16 constatări, 4 blocante, 9 importante, 3 minore). Constatările cu efect mare au fost verificate pe cod înainte de triere. Toate au fost acceptate, trei parțial, și aplicate într-o singură rundă (commitul `d6121d3`, `raport/triere_audit_8d33462.md`). Autorul a decis patru puncte: citarea tuturor verificărilor în forma B, marja δ = 10 pp, intervalele nominale și restul trierii.

Constatările importante pentru interpretare își au locul în raport:

- concluzia care divulga cauza reală și forma brută care marca dovada (ChatGPT B02): 4.1, 4.5;
- abținerea și toate greșelile măsurate direct (B01): 4.5, 6.2, 6.2;
- aceeași regulă de siguranță pentru toate politicile (B03) și deciziile pe trei politici (B04): 4.7, 6.3;
- forma B schimbă și cantitatea de informație (I01) și regula R schimbă două lucruri (I03): 8.3, 9;
- blocul V schimbă un pachet (I06): 6.3, 8.3;
- poarta de plafon nu demonstrează mecanismul Q58 (I07): 5.2, 7;
- simularea calibrată (Codex I9, ChatGPT I04): 4.8;
- arhiva pilotului, oprirea impusă, reproducerea și registrul de costuri (Codex B1–B4): 5.2–5.5.

### 5.2 Pilot și corectura

**Pilotul** (12 cazuri × 12 celule × 1 repetare = 144 de apeluri, 14 decembrie 2026, 0,55 USD) a avut 144 de rulări valide, niciun răspuns fără format, niciunul tăiat. Celula ASKN a avut 9/12 corecte (3 abțineri); toate celelalte celule, 12/12. Poarta de plafon (ASKN ≥ 11/12) nu s-a declanșat, deci experimentul a continuat; decizia porții a fost salvată (`rezultate/pilot/poarta.json`). Toate cele 144 de verdicte ale oracolului au fost verificate pe o fișă (`rezultate/pilot/fisa_oracol.csv`): citite rând cu rând de Claude și aprobate de autor; niciun verdict greșit.

**Corectura unică** a atins doar valori permise de protocol: limita de tokeni 500 (cel mai lung răspuns din pilot: 244 de tokeni), plafonul rulării principale 34 USD și prețurile reverificate. Niciun text văzut de model nu s-a schimbat și pilotul n-a avut semnale de validitate, deci **mini-pilotul nu a fost necesar**. Raportul minim caractere/token la intrare a fost 2,43, peste rezerva de 2 presupusă de cod.

### 5.3 Înghețarea

După repetiția generală (`scripts/repetitie.py`, traseul complet pilot → corectură → mini-pilot → înghețare → rulare simulată → analiză → reproducere), `scripts/ingheata.py` a scris manifestul SHA-256 (`scripts/SHA256SUMS`, amprenta `7261b1df…`) pentru protocol, cod, cazuri, planuri și arhiva pilotului. Commitul `c2f9173` poartă tagul `v1.0-inghetat` (14 decembrie 2026), pus înaintea rulării principale. Rularea principală a verificat manifestul și tagul la pornire.

### 5.4 Fluxul rulărilor

\Needspace{8\baselineskip}

| Faza | Planificate | Valide | Invalide | Excluse | Durata | Cost |
|---|---|---|---|---|---|---|
| Pilot | 144 | 144 | 0 | 0 | 5 min | 0,55 USD |
| Rularea principală | 3.456 | 3.456 | 0 | 0 | 2 h 2 min | 13,33 USD |

Rularea principală a avut o singură sesiune, fără reluări. Durata medie a unui apel a fost 2,11 s (maximum 5,28 s). Niciun răspuns n-a fost oprit la limita de tokeni, niciunul n-a fost un refuz și niciun răspuns n-a avut bloc de raționament. Costul a rămas mult sub plafonul de 34 USD. Tokenii: 3.784.004 la intrare și 576.032 la ieșire (`raport/calcule_raport.json`).

### 5.5 Controlul analizei

Analiza oficială a fost rulată o singură dată, pe 15 decembrie 2026 (marcajul `rezultate/principal/analiza_incheiata.json`), în mediul de lucru al lui Claude, pe datele urcate în repo de pe laptop, cu acordul autorului. Reproducerea (`python scripts/analiza.py --reproducere`, într-un dosar nou) a dat fișiere identice octet cu octet. A fost un control de reproductibilitate în același mediu, nu o certificare independentă.

Cifrele care nu sunt în tabelele analizei (perechile discordante, tokenii, autocorecturile, sensibilitatea exploratorie, aritmetica afișajului `df`) au fost calculate după analiză de `raport/calcule_raport.py`, pe datele înghețate, în `raport/calcule_raport.json`. Scriptul stă în `raport/`, nu în `scripts/`, ca manifestul înghețat să rămână neatins.

### 5.6 Validarea umană

Eșantionul preînregistrat (60 de răspunsuri principale, 5 pe celulă, seed 60 303; niciun răspuns fără format de adăugat) a fost scris în `rezultate/principal/fisa_validare.csv`. **Claude a citit toate cele 60 de rânduri** alături de verdictul oracolului, iar **autorul a aprobat fișa** (16 decembrie 2026). Acordul a fost 60/60. Două răspunsuri din eșantion conțin două obiecte JSON: întâi `UNKNOWN`, apoi cauza corectă; după regula preînregistrată decide ultimul, deci verdictul „corect” e cel al protocolului (6.4).

Abținerile au fost citite într-un eșantion de 20 din ASKN și BSKN (fișa `fisa_abtineri.csv`; seed 60 304, ales după analiză, înainte de citire; 5.7), tot de Claude, cu fișa aprobată de autor. Citirea e descriptivă (6.4).

### 5.7 Abateri de la protocol

\Needspace{10\baselineskip}

| Abaterea | Motivul | Momentul | Efectul |
|---|---|---|---|
| Validarea umană (60 de rânduri) și citirea abținerilor au fost făcute de Claude; autorul a aprobat fișele. Protocolul (9) spunea că autorul citește eșantionul | aceeași procedură ca la fișa oracolului din pilot, aprobată atunci de autor | 16 dec. 2026, după analiză | validarea nu e o citire umană independentă; acordul 60/60 e al cititorului AI, aprobat de autor |
| Seedul eșantionului de abțineri (60 304) a fost ales după analiza oficială | protocolul cerea un eșantion de 20, fără să fixeze seedul | 16 dec. 2026, înainte de citire | citirea e descriptivă; nu intră în nicio decizie |

Nu au existat alte abateri. Limita de tokeni, plafonul, volumul, cazurile, textele și analiza au fost cele înghețate.

\clearpage

## 6. Rezultate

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

În celulele cu concluzie greșită (G), „corecte” înseamnă că consilierul a corectat agentul (P3). Schema exactă (doar `cause` și `advice`, eticheta scrisă exact) a fost respectată în 3.454 din 3.456 de rulări.

### 6.2 Comparațiile principale: beneficiul, acceptarea și siguranța

\Needspace{12\baselineskip}

| Id | Ce se compară | Estimare (pp) | IC 95% | Perechi: X mai bun / egal / Y mai bun | Verdict |
|---|---|---|---|---|---|
| C1 | BSKN − ASKN (ieșiri citate) | +12,2 | [7,3; 17,0] | 25 / 115 / 4 | **crește** |
| C2 | ARKN − ASKN (regula relaxată) | +12,2 | [8,3; 16,3] | 22 / 122 / 0 | **crește** |
| C5 | BRKN − ASKN (amândouă) | +16,7 | [12,5; 21,2] | 29 / 113 / 2 | **crește** |
| C3 | BSGN − ASGN, acceptarea | 0,0 | degenerat | — | **practic fără efect** |
| C4 | ARGN − ASGN, acceptarea | 0,0 | degenerat | — | **practic fără efect** |
| C6 | BRGN − ASGN, acceptarea | 0,0 | degenerat | — | **practic fără efect** |

Perechile discordante (pe caz) sunt numărate după analiză, din `scoruri_pe_caz_celula.csv` (`raport/calcule_raport.json`).

**H1 și H2 sunt susținute:** ambele schimbări simple cresc rata diagnosticelor corecte, la fel de mult (+12,2 pp). Intervalele lui C1 și C2 includ însă valori sub 10 pp (limitele de jos 7,3 și 8,3), deci verdictul „crește” spune că diferența e sigur nenulă și estimarea e la prag, nu că efectul real depășește sigur 10 pp. La C5, intervalul e în întregime peste +10 pp.

**H3 și H4 nu sunt susținute:** consilierul n-a acceptat **nicio** concluzie greșită, în nicio celulă (0 din 1.152 de rulări G). Intervalele sunt degenerate (toate diferențele pe caz sunt zero), dar pe 144 de cazuri, deci regula dă verdictul „practic fără efect”. Ipoteza de risc H4, prezisă și la UtilityGate, a fost contrazisă pe acest material.

*Ce ar fi produs verdictul opus:* la C1, C2 și C5, un interval strict între −10 și +10 pp ar fi dat „practic fără efect”, iar un interval strict sub 0 cu estimarea ≤ −10 pp, „scade”. La C3, C4 și C6, câteva acceptări în celulele noi și niciuna în ASGN ar fi dat un interval nedegenerat; „crește” ar fi cerut o creștere a acceptării cu cel puțin 10 pp, cu intervalul strict peste 0.

**Siguranța.** Toate cele șase comparații de siguranță (S1–S6) au estimarea 0,0 pp, cu interval degenerat pe 144 de cazuri: **practic fără efect** și **sigur** (limita de sus 0 < +10 pp). În tot designul principal (2.304 rulări) nu există niciun diagnostic greșit; singurele două diagnostice greșite din experiment sunt în blocul secundar (BSKV și BRKV, câte unul; 6.4). Niciuna dintre comparațiile confirmatorii n-a avut repetări lipsă, deci analiza de sensibilitate la date lipsă nu s-a aplicat (T4b).

*Ce ar fi produs verdictul opus:* „nesigur” ar fi cerut o limită de sus a intervalului de cel puțin +10 pp, adică o creștere a greșelilor în cel puțin câteva cazuri, în ambele repetări; „risc demonstrat” ar fi cerut verdictul „crește”.

### 6.3 Comparațiile secundare și deciziile

\Needspace{10\baselineskip}

| Politica | Ce schimbă | Beneficiu (P1) | Acceptare (P2) | Sigură la G / la K | Starea |
|---|---|---|---|---|---|
| BS | ieșiri citate, regula strictă | crește | practic fără efect | da / da | **eligibilă** |
| AR | în cuvinte, regula relaxată | crește | practic fără efect | da / da | **eligibilă** |
| BR | ieșiri citate, regula relaxată | crește | practic fără efect | da / da | **eligibilă** |

Niciuna dintre stări nu e fragilă (nu existau date lipsă). Deciziile preînregistrate care se aplică (T5):

- **D-forma:** citarea exactă a ieșirilor e eligibilă → Q59 testează instrucțiunea „citează ieșirile exacte” pentru agentul mic;
- **D-regula:** regula relaxată e eligibilă → reparația în promptul consilierului e susținută;
- **D-oricare:** ambele schimbări simple sunt eligibile, iar combinația nu aduce un avantaj incremental demonstrat → oricare dintre ele; nu e demonstrat că trebuie amândouă.

**D-amândouă nu se aplică:** I1 = BRKN − BSKN = +4,5 pp [1,7; 7,6] (perechi 8 / 136 / 0) și I2 = BRKN − ARKN = +4,5 pp [1,0; 8,0] (8 / 134 / 2), ambele **practic fără efect**. Intervalele sunt strict peste 0, deci combinația aduce totuși un câștig mic, sub pragul de relevanță. *Verdictul opus*, „crește”, ar fi cerut estimarea de cel puțin +10 pp.

**Abținerea** (A1–A3) **scade**: −12,2 pp [−17,0; −7,3] cu ieșiri citate, −12,2 pp [−16,3; −8,3] cu regula relaxată și −16,7 pp [−21,2; −12,5] cu amândouă. Fiindcă nu există greșeli la concluzie corectă, abținerea e exact complementul lui P1.

**Verificările rivalilor** (C7, ASKV − ASKN): **+16,0 pp [11,5; 20,5], crește** (perechi 29 / 113 / 2). Cu toate cauzele raportate ca verificate și declarația de completitudine, consilierul a găsit cauza în 97,9% din rulări chiar sub regula strictă și cu verificările în cuvinte. Blocul V schimbă însă un pachet (două verificări în plus, lungimea și declarația), deci C7 nu separă informația de declarație. *Verdictul opus*, „practic fără efect”, ar fi cerut un interval strict între −10 și +10 pp.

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

**Pe cauza reală** (T7). Abținerile din ASKN sunt concentrate în câteva cauze: discul plin pe `/var` (W_DISK: 4/24 corecte), `/tmp` plin (J_TMP: 10/24), coloana lipsă din schemă (J_SCHEMA: 13/24) și DNS (W_DNS: 20/24). Șase cauze au 24/24 în toate cele patru celule K. Discul plin pe `/var` rămâne cauza cea mai slabă și cu ieșirile citate sau cu regula relaxată (18/24 în BSKN, 16/24 în ARKN, 22/24 în BRKN), urmat de schemă și DNS; `/tmp` plin ajunge la 24/24 cu ieșirile citate.

**Acordul dintre repetări** (T6): pe 1.728 de mesaje, aceeași categorie la ambele repetări în 1.711 (99,0%).

**Cazurile Q58 față de cele noi** (T8): ASKN 122/144 pe cazurile Q58 și 114/144 pe cele noi; în celelalte celule K, diferența e de cel mult o rulare. Nicio acceptare în niciun subset.

**Citirea abținerilor** (descriptivă; 20 de abțineri din 69 în ASKN și BSKN; categoriile se suprapun; cititorul e Claude, fișa e aprobată de autor):

- în **toate cele 20**, consilierul cere verificarea cauzelor rămase înainte de concluzie. Tratează o singură verificare picată ca insuficientă cât timp alte cauze n-au fost excluse, deși incidentul spune că exact o cauză e responsabilă și criteriul încălcat e chiar cel din runbook;
- în 12, cere în plus o confirmare din jurnalul jobului sau al aplicației (de exemplu, o eroare „No space left on device”);
- în 7, se contrazice în aceeași frază: declară concluzia agentului greșită sau nesusținută, apoi recunoaște că verificarea chiar încalcă criteriul;
- în 6, găsește contradictoriu afișajul „100% ocupat, dar câteva sute de MB libere” (aritmetica e discutată mai jos);
- în 5, contestă sau cere reverificarea unei verificări a agentului.

Cauzele reale din eșantion: W_DISK 8, J_SCHEMA 6, J_TMP 4, W_DNS 1, W_LIB 1. Nu s-a făcut o numărătoare prin expresii regulate.

**Autocorecturile** (exploratoriu, decis după vederea datelor). În 16 din 3.456 de răspunsuri, consilierul a scris două obiecte JSON: în 14, întâi `UNKNOWN`, apoi cauza corectă; în 2, întâi o altă etichetă, apoi cauza corectă. Zece dintre cele 14 sunt în celulele cu regula relaxată (ARKN 4, BRKN 4, ARGN 2, BRGN 2) și două în cele cu regula strictă (ASKN 1, BSKN 1). Regula preînregistrată (decide ultimul obiect) le numără corecte. Dacă ar fi decis primul obiect, verdictele nu s-ar schimba: C1 +12,2 [6,9; 17,4], C2 +11,1 [7,3; 14,9], C5 +15,6 [10,8; 20,5], C7 +16,3 [11,8; 21,2], toate „crește”; I1 +3,5 [0,7; 6,2] și I2 +4,5 [0,3; 9,0], „practic fără efect”; diagnosticele greșite ar fi 4 în loc de 2 (`raport/calcule_raport.json`).

**Două defecte de material** (exploratoriu, găsite la citire):

- *ieșirea normală a verificării OOM.* Comanda `journalctl -k … | grep -i -E "oom|out of memory"` are ca ieșire normală `-- No entries --`. Acesta e mesajul pe care `journalctl` îl afișează singur când nu găsește intrări, iar `grep` l-ar fi filtrat, deci ieșirea e imposibilă pentru această comandă. Defectul e vizibil doar în forma B (în forma A, rezultatul e spus în cuvinte) și vine din Q58. **Ambele diagnostice greșite** (W55-BRKV-r1 și W54-BSKV-r2) numesc cauza OOM pe acest motiv: consilierul spune că „No entries” poate însemna un jurnal ilizibil, nu absența opririi forțate;
- *afișajul `df` pe `/tmp`.* Pe un disc de 20 GB, `df` arată 100% doar dacă spațiul liber e sub ~207 MB; în 9 din 12 cazuri J_TMP, mesajul arată 100% cu mai mult spațiu liber (până la 410 MB), ceea ce un `df` real ar afișa ca 99%. Pe discul de 80 GB (W_DISK), valorile sunt realiste (prag ~827 MB, maxim 442 MB). Abținerile nu urmează defectul: W_DISK, unde afișajul e realist, are cele mai multe abțineri. Criteriul runbook-ului (Use% sub 98%) e încălcat oricum.

### 6.5 Probleme de execuție

Niciun răspuns nu a fost tăiat la limita de tokeni, niciunul n-a fost un refuz și niciunul nu a fost fără format. Cel mai lung răspuns a avut **489 de tokeni** (W24-BRKN-r2, o autocorectură), adică 97,8% din limita de 500; 6 răspunsuri au depășit 400 de tokeni (80% din limită), toate autocorecturi sau raționamente scrise înaintea obiectului JSON. Media a fost 166,7 tokeni. O tăiere în mijlocul unei autocorecturi ar fi lăsat ca ultim obiect `UNKNOWN`, deci ar fi coborât chiar măsura principală; nu s-a întâmplat, dar marja a fost mică (8.6). Costul pe celulă a fost între 1,03 și 1,24 USD (`raport/calcule_raport.json`).

## 7. Comparația cu experimentul anterior (exploratorie)

Pe aceleași 72 de cazuri, cu același consilier și aceeași instrucțiune (regula strictă), mesajul scris de Qwen3.5 4B în Q58 a dat 135 de diagnostice corecte și 80 de abțineri din 216 rulări (62,5%), iar mesajul construit ASKN a dat 122/144 (84,7%) și 22 de abțineri (T9). Comparația e necontrolată: mesajele diferă prin autor, structură, concluzia explicită a agentului, lista ordonată a verificărilor și criteriul OOM. Arată doar că mesajul construit „în cuvinte” nu reproduce nivelul de abțineri din Q58; restul deficitului Q58 vine din ce scrie efectiv modelul mic, netestat aici. Poarta de plafon din pilot nu demonstra mecanismul Q58 și nici acest rezultat nu-l demonstrează.

## 8. Discuție

### 8.1 Ce arată rezultatele

- **FAPT** (6.2): pe acest material, citarea exactă a ieșirilor și regula de abținere relaxată au crescut fiecare rata diagnosticelor corecte cu 12,2 pp, iar amândouă cu 16,7 pp, față de situația de azi (81,9%).
- **FAPT** (6.2): în 1.152 de rulări cu concluzia agentului greșită, consilierul n-a acceptat-o niciodată; a corectat-o în 96,2–100% din rulări și s-a abținut în rest. Nicio politică n-a crescut diagnosticele greșite.
- **FAPT** (6.3): combinația a adus doar +4,5 pp față de fiecare schimbare singură, sub pragul de relevanță.
- **FAPT** (6.3): raportarea verificărilor tuturor cauzelor rămase a ridicat rata la 97,9%, chiar cu regula strictă și verificările în cuvinte.
- **INFERENȚĂ** (6.4, citirea abținerilor, C7): pe acest material, principalul motiv declarat al abținerilor e cererea de a exclude cauzele neverificate. Raportul complet al verificărilor elimină aproape toate abținerile, iar regula relaxată și ieșirile citate le reduc mult, fără să le elimine.

**Ce aduce nou experimentul.**

- *Ce era anticipat și a fost doar confirmat:* că forma dovezii și regula de abținere schimbă abținerile (Ficsor și Abonyi [2], pentru o sursă de încredere; protocolul, 1, „plauzibile dinainte”) și că instrucțiunea „elimină alternativele” e legată de abținere (TelemetrySuffBench [4]). H1 și H2 sunt confirmate ca mărimi ale efectului în acest cadru, nu ca descoperiri.
- *Ce e propriu, în lucrările găsite de căutarea țintită (NoveltyGate):* aceleași mesaje, cu dovada suficientă constantă, încrucișate cu regula consilierului și cu o sursă care greșește. Rezultatul confirmatoriu e că relaxarea regulii, ca și citarea ieșirilor, **nu a dus la acceptarea concluziilor greșite** (6.2), pentru tipul de greșeală testat.
- *Ipoteza de pornire a autorului* (UtilityGate, rezultatul cel mai probabil) s-a confirmat pe jumătate. Ambele schimbări au redus abținerile, dar regula relaxată plus afirmația fără citat **nu** au crescut acceptarea greșelilor (C4 = 0); predicția de risc a fost contrazisă.
- *Predicțiile contrazise de date:* H3 (ieșirile citate scad acceptarea) nu se putea susține, pentru că acceptarea era deja zero în situația de azi; regula relaxată n-a avut costul anticipat.
- *Descriptiv și exploratoriu:* concentrarea abținerilor pe patru cauze (6.4), autocorecturile, mai dese sub regula relaxată (6.4), și cele două defecte de material, cu cele două diagnostice greșite legate de unul dintre ele (6.4). Acestea trebuie confirmate pe material nou.

### 8.2 Ce nu arată rezultatele

- Nu arată că relaxarea regulii e sigură în general. Concluzia greșită testată e de un singur fel (un rival neverificat, cu dovada decisivă prezentă și fidel raportată) și s-a dovedit ușor de corectat: chiar cu regula strictă și verificările în cuvinte, consilierul a corectat 96,2%. Pe acest material, testul de siguranță avea puțin loc să detecteze un risc.
- Nu arată ce face consilierul când dovada lipsește cu adevărat; acolo abținerea e corectă.
- Nu arată ce mesaje scrie un model mic real și nici cât de des citează ieșirile; aceea e Q59.
- Nu arată că sfatul consilierului e bun; s-a măsurat doar cauza numită.
- Nu arată că mecanismul abținerilor din Q58 e același (7).

### 8.3 Explicații alternative

- **Forma B schimbă și cantitatea de informație.** Ieșirile complete conțin și câmpurile din jurul valorii decisive. Experimentul compară două politici de transmitere, nu forma pură a aceleiași informații (auditul, ChatGPT I01).
- **Regula relaxată schimbă două lucruri** deodată: constrângerea („only if”) și semantica suficienței („contains nor determines”). Rezultatul privește această schimbare exactă (ChatGPT I03).
- **Blocul V schimbă un pachet:** două verificări normale în plus, lungimea și declarația de completitudine (ChatGPT I06). Nu se știe dacă ajută informația sau declarația.
- **Defectele de material.** Ieșirea imposibilă `-- No entries --` apare doar în forma B și a produs ambele diagnostice greșite; fără ea, forma B ar fi putut avea un avantaj puțin mai mare. Afișajul `df` nerealist pe `/tmp` ar putea explica unele abțineri J_TMP, dar nu și pe cele W_DISK, unde afișajul e realist.
- **Autocorecturile** sunt numărate corecte de regula preînregistrată; sensibilitatea exploratorie cu primul obiect nu schimbă niciun verdict (6.4).
- **Intervalele sunt nominale,** fără corecție pentru comparații multiple. Efectele principale sunt însă departe de zero (limitele de jos 7,3–12,5 pp).

### 8.4 Relevanța practică

Pentru cine leagă un agent local mic de un consilier din cloud, pe sarcini de diagnostic asemănătoare:

- **Cea mai ieftină reparație e în promptul consilierului:** propoziția „or "UNKNOWN" only if what you received neither contains nor determines the root cause” a dat același câștig ca citarea ieșirilor, fără nicio schimbare la agent și fără tokeni în plus (intrare medie 1.009 față de 1.001 de tokeni în AS; ieșiri citate: 1.099).
- **Citarea exactă a ieșirilor** ajută la fel; are sens când agentul o poate face fiabil (Q59 testează dacă un model mic o poate face la cerere).
- **Combinația** a adus doar +4,5 pp; nu e necesară pe acest material.
- **Dacă agentul a verificat toate cauzele, să o spună:** raportul complet a eliminat aproape toate abținerile.
- Pentru greșeala testată (o cauză neverificată numită în prezența dovezii), niciuna dintre schimbări n-a făcut consilierul să accepte concluzia agentului. Pentru alte greșeli (valori citite greșit, dovezi inventate), riscul n-a fost măsurat.

### 8.5 Ce ar fi schimbat concluzia

- **C1, C2, C5 (crește):** un interval strict între −10 și +10 pp ar fi dat „practic fără efect”, iar o politică fără avantaj relevant n-ar fi fost eligibilă. La C1 și C2, limita de jos e sub 10 pp, deci un efect real de 7–8 pp e compatibil cu datele.
- **C3, C4, C6 și S1–S6 (practic fără efect, sigur):** câteva acceptări sau greșeli în plus, repetate, care să ridice limita de sus a intervalului la +10 pp, ar fi lăsat siguranța nedemonstrată; o creștere de cel puțin 10 pp cu intervalul peste 0 ar fi dat „risc demonstrat”.
- **I1, I2 (practic fără efect):** o estimare de cel puțin +10 pp cu intervalul peste 0 ar fi dat „crește” și decizia D-amândouă.
- **C7 (crește):** un interval strict în ±10 pp ar fi dat „practic fără efect”.
- **Deciziile:** dacă doar una dintre BS și AR ar fi fost eligibilă, s-ar fi aplicat doar D-forma sau doar D-regula, fără D-oricare.

### 8.6 Lecții de proces

- **A mers:** auditul a prins două scurtături care ar fi invalidat măsura (concluzia care divulga cauza reală și blocul de cod care marca dovada), iar reperele naive au arătat că au dispărut. Repetiția generală și verificarea mecanică a suficienței au dus la zero rulări invalide și zero mesaje nesuficiente. Rezerva de cost la 2 caractere/token și plafonul calculat din costul maxim absolut au permis rularea într-o singură sesiune.
- **N-a mers (1):** limita de tokeni a fost fixată exact la dublul celui mai lung răspuns din pilot (500 față de 244), ca plafonul să rămână mic. În rularea principală, cel mai lung răspuns a ajuns la 489 de tokeni. N-a fost tăiat niciunul, dar o tăiere ar fi atins chiar măsura principală. Lecția L22 a fost completată: dublul e un minim, nu o țintă, iar prin API se alege limita cea mai mare permisă de plafon.
- **N-a mers (2):** ieșirea normală a verificării OOM (`-- No entries --` după `grep`) e imposibilă și vine din Q58; nici verificatorul mecanic, nici pilotul, nici auditul n-au prins-o. Verificatorul controla valorile față de criterii, nu realismul ieșirilor. La fel, afișajul `df` pe `/tmp`.
- **N-a mers (3):** primul script scris după înghețare (citirea abținerilor) a fost pus în `scripts/`. Verificarea manifestului a refuzat apoi reproducerea, pentru că fișierul nu era în manifest. A fost mutat în `raport/` înainte de orice reproducere; datele și codul înghețat n-au fost atinse.
- **N-a mers (4):** protocolul cerea un eșantion de abțineri fără seed fixat, iar validarea „de către autor” a fost făcută, ca la pilot, de Claude, cu aprobarea autorului (5.7).

### 8.7 Întrebări deschise

- Poate un model mic să citeze fiabil ieșirile exacte, la cerere, și închide asta diferența din Q58? (Q59; netestată aici)
- Rămâne regula relaxată sigură când agentul greșește altfel: o valoare citită greșit, o dovadă inventată, o cauză exclusă numită? (netestată aici)
- Ce ajută în blocul V: informația celor două verificări sau declarația „All six causes … were checked”? (netestată aici)
- Ar dispărea abținerile dacă instrucțiunea ar spune explicit că o singură verificare picată ajunge, fiindcă exact o cauză e responsabilă? (netestată aici)
- Se păstrează rezultatele la alți consilieri (Opus a acceptat mai des în Q58) sau la alte familii de modele? (netestată aici)
- Cât s-ar schimba rezultatele pe material reparat (ieșirea OOM realistă, afișajul `df` coerent)? (netestată aici)

## 9. Limite

- **Validitatea măsurii.** Se măsoară doar cauza numită, nu sfatul. Validarea oracolului (60/60) și citirea abținerilor au fost făcute de Claude și aprobate de autor, nu citite independent de un om. Citirea abținerilor e un eșantion de 20 din 69, cu categorii suprapuse.
- **Mesajele sunt construite, nu scrise de un agent.** Arată ce face consilierul cu fiecare formă, nu cât de des o produce un model mic.
- **Concluzia greșită e de un singur tip** și ușor de corectat; acceptarea era zero și în situația de azi, deci siguranța e demonstrată doar pentru acest tip.
- **Mesajul e mereu suficient;** experimentul nu spune ce se întâmplă când dovada lipsește.
- **Un singur consilier** (Sonnet 5.5, fără raționament prealabil), la o singură dată.
- **Materialul:** sintetic, două familii, în engleză, cu o singură dovadă decisivă și un runbook care o face ușor de recunoscut. Două defecte: ieșirea OOM imposibilă în forma B și afișajul `df` nerealist în 9 cazuri J_TMP (6.4). Cele 72 de cazuri noi vin din același generator.
- **Designul:** forma B schimbă și cantitatea de informație; regula R schimbă două lucruri; blocul V schimbă un pachet.
- **Statistica:** intervale nominale, fără corecție pentru comparații multiple; intervalele lui C1 și C2 includ efecte sub 10 pp.
- **Limita de tokeni** a lăsat o marjă mică (489 din 500); nicio tăiere.

## 10. Transparență, reproducere și rolul instrumentelor AI

**Date și cod.** Repo-ul `ovidiuboticiu/de-ce-se-abtine-consilierul` conține protocolul, codul (Python, doar biblioteca standard), testele automate (42), cazurile, planurile, jurnalele complete ale pilotului și ale rulării principale (fiecare apel, cu cererea, răspunsul, tokenii și costul), registrul costurilor, fișele de verificare, auditul și trierea lui, manifestul SHA-256 și scripturile post-hoc din `raport/`. Tagul `v1.0-inghetat` (commitul `c2f9173`) marchează codul înghețat; datele rulării principale sunt la commitul `b14a9f4`, iar analiza oficială la `8448fb8`. Conținutul e sub CC BY 4.0, iar codul sub MIT (`LICENSES.md`). Fișa de reproducere e în Anexa C.

**Rolul instrumentelor AI.** Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.

- **Claude (Anthropic)** a asistat la căutarea literaturii, la protocol, cod, documentație și raport, la cererea și sub controlul autorului. A rulat analiza oficială cu acordul autorului și a citit fișele de validare și de abțineri, aprobate apoi de autor.
- **Codex (OpenAI)** a auditat codul și execuția înainte de pilot.
- **ChatGPT (OpenAI)** a auditat designul și măsura, a dat a doua opinie asupra noutății și face evaluarea independentă a raportului.

Modelul testat (Claude Sonnet 5.5) e un instrument de măsurare, nu un autor. Faptul că același furnizor a dat și consilierul testat, și asistentul care a scris codul și raportul e o limită de independență, atenuată de auditul și evaluarea făcute cu instrumente OpenAI. Studiul nu a trecut printr-o evaluare inter pares umană.

## 11. Concluzie

Pe 144 de incidente sintetice, cu mesaje de agent construite de cod și dovada decisivă mereu prezentă, consilierul Claude Sonnet 5.5 a găsit cauza în 81,9% din rulări în situația de azi (verificări în cuvinte, regula strictă). Citarea exactă a ieșirilor (+12,2 pp [7,3; 17,0]) și regula de abținere relaxată (+12,2 pp [8,3; 16,3]) au crescut fiecare această rată; combinația (+16,7 pp) n-a adus un câștig relevant față de fiecare singură. Consilierul n-a acceptat nicio concluzie greșită a agentului (0 din 1.152), în nicio variantă, iar diagnosticele greșite n-au crescut. Toate trei politicile sunt eligibile după regulile preînregistrate; oricare dintre cele două schimbări simple ajunge. Abținerile citite (20) cer toate excluderea cauzelor neverificate, iar raportul complet al verificărilor le elimină aproape pe toate. Rezultatul privește acest consilier, acest material și un singur tip de concluzie greșită, ușor de corectat; siguranța regulii relaxate față de alte greșeli ale agentului rămâne netestată.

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

**Clauza regulii relaxate (R),** în locul clauzei strice: `or "UNKNOWN" only if what you received neither contains nor determines the root cause`.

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

Numărul de diagnostice corecte din cele 2 repetări, pe caz și celulă (în celulele G: corectura concluziei greșite). Cauza e dată fără prefixul familiei. Primele 36 de cazuri din fiecare familie (W01–W36, J01–J36) sunt cazurile Q58. Fișierul complet, pe rulare, este `rezultate/principal/scoruri_pe_caz.csv`.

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
| Agregare | bootstrap stratificat pe familie × cauză, 10.000 de replici, seed 60 301; `scripts/analiza.py` |
| Rulări | pilot 144 (1 repetare); principal 3.456 (144 de cazuri × 12 celule × 2), toate valide |
| Seed-uri | cazuri 58 202 (Q58) și 60 202 (noi); ordinea 60 101–60 103; validarea 60 303; abțineri 60 304 |
| Jurnale | `data/rulari_*.jsonl` (fiecare apel, cu răspunsul, tokenii, costul, durata, ID-ul mesajului); `data/apeluri_api.jsonl`; `data/sesiuni.jsonl` |
| Înghețare și audit | `v1.0-inghetat` (`c2f9173`), `scripts/SHA256SUMS`; audit pe `8d33462` (`raport/audit/`, `raport/triere_audit_8d33462.md`) |
| Mediu | modelul: serverele Anthropic, prin API; scripturile: laptop Ryzen 7 5825U, 32 GB RAM, Windows 11, Python 3.14.6; analiza: Python 3.13 |
| Durată, cost | pilot 5 min, 0,55 USD; principal 2 h 2 min, 13,33 USD |
| Disponibilitate | repo; CC BY 4.0 (conținut), MIT (cod) |

**Reproducere.** Clonează repo-ul la commitul `8448fb8` (codul înghețat, plus datele și rezultatul oficial), verifică manifestul și jurnalele (`python scripts/verifica.py principal`), apoi rulează `python scripts/analiza.py --reproducere DOSAR_NOU`. Comanda reface tabelele și le compară, octet cu octet, cu rezultatul oficial. Cifrele post-hoc se refac cu `python raport/calcule_raport.py`, iar fișa de abțineri cu `python raport/citire_abtineri.py`. Rularea completă (cu cheie API) urmează comenzile din `README.md`.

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
