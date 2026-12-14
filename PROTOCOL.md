# Protocol — De ce se abține consilierul? (Q60)

**Stare:** înghețat, tag `v1.0-inghetat` (manifestul în `scripts/SHA256SUMS`).

Experimentul Q60 din `triere-cercetare`, continuarea lui Q58 ([`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic), DOI [10.5281/zenodo.25166753](https://doi.org/10.5281/zenodo.25166753)). Protocolul urmează `standarde/protocol_model.md`. Regulile tehnice pentru cod sunt în `standarde/cerinte_cod.md` și se verifică prin teste automate (`teste/`), deci nu se repetă aici. Până la înghețare, acest document este un proiect de preînregistrare.

---

## 1. Întrebarea

**Întrebarea.** Când un consilier mare primește concluzia unui agent mic, ce reduce abținerile inutile fără să-l facă să accepte concluziile greșite ale agentului: forma dovezii, regula de abținere a consilierului sau amândouă?

**De unde vine.** În Q58, consilierul Claude Sonnet 5.5 s-a abținut (`UNKNOWN`) la 80 din 216 mesaje scrise de agentul local Qwen3.5 4B, deși valoarea decisivă apărea în aproape toate mesajele. Din transcrierea completă, același consilier a găsit cauza în 212 din 216 cazuri. Q58 compara însă canale întregi, deci nu putea spune de ce (raportul Q58, 7.1 și 7.3; evaluarea independentă, C01). Citirea exploratorie a motivelor declarate (`triere-cercetare/pregatire/Q60/citire_abtineri_q58.md`) amestecă patru explicații: alternativele neverificate, lipsa ieșirii brute, dovada contestată și erorile din mesaj.

**Ipotezele.** Toate privesc schimbările exacte de text descrise în 2.1, față de situația de azi (dovada în cuvintele agentului + regula strictă din Q58, „AS”):

- *Principale (confirmatorii):*
  - **H1 (forma):** cu regula strictă, ieșirile complete citate exact cresc rata diagnosticelor corecte față de aceleași verificări spuse în cuvinte (C1);
  - **H2 (regula):** cu dovada în cuvinte, regula relaxată (o propoziție schimbată în instrucțiune, 2.1) crește rata diagnosticelor corecte (C2);
  - **H3 (forma, acceptarea):** cu regula strictă, ieșirile citate scad acceptarea concluziilor greșite ale agentului (C3);
  - **H4 (regula, riscul):** cu dovada în cuvinte, regula relaxată crește acceptarea concluziilor greșite (C4). H4 e o **ipoteză de risc**; criteriul de **siguranță** din decizii (6.3) e separat: non-inferioritate, la marja δ = 10 pp.
  - Combinația (BR) e comparată la fel cu AS (C5, C6).
- *Siguranță (confirmatorii, 6.3):* toate diagnosticele greșite, la concluzie greșită (S1–S3) și la concluzie corectă (S4–S6).
- *Secundare (confirmatorii, fiecare cu verdictul ei):* abținerea la concluzie corectă (A1–A3); avantajul incremental al combinației față de fiecare schimbare singură (I1, I2); efectul adăugării verificărilor normale ale celor doi rivali, cu declarația de completitudine (C7, blocul secundar).
- *Exploratorii:* comparațiile descriptive D1–D8, ratele pe cauză, subsetul Q58 față de cazurile noi, acordul dintre repetări.

**Ce rezultat ar susține fiecare răspuns și ce decizie s-ar schimba** (tabelul UtilityGate, aprobat de autor pe 14 dec. 2026, corectat la trierea auditului; regulile exacte sunt în 6.3):

| Rezultat | Decizia |
|---|---|
| Ieșirile citate exact aduc avantaj demonstrat, fără creștere relevantă a diagnosticelor greșite | Q59 testează instrucțiunea „citează ieșirile exacte” pentru agentul mic |
| Regula relaxată aduce avantaj demonstrat, fără creștere relevantă a diagnosticelor greșite | Reparația în promptul consilierului e susținută; dacă forma nu ajută, Q59 se reformulează sau dispare |
| Combinația aduce avantaj și față de fiecare schimbare singură, fără risc | Se recomandă amândouă |
| Risc demonstrat (diagnosticele greșite cresc) | Politica respectivă nu se recomandă; compromisul se documentează |
| Nicio politică cu avantaj relevant, sau dovezi insuficiente | Q59 se amână; „mecanismul e în altă parte” nu se afirmă, doar „nu s-a detectat un avantaj relevant în aceste condiții” |

**UtilityGate (L34)** — `triere-cercetare/pregatire/Q60/utilitygate_q60.md`, verdict **trece**, aprobat de autor:

1. *Cine folosește rezultatul:* constructorii de agenți locali care cer ajutor unui model din cloud (ce pun în mesaj, ce regulă dau consilierului); autorul, pentru Q59.
2. *Ce decizie ia:* ce instrucțiune primește agentul mic (să citeze ieșirile exacte sau nu) și ce regulă de abținere primește consilierul.
3. *Rezultatul cel mai probabil:* dovada brută și regula relaxată reduc fiecare abținerile; cu concluzie greșită, dovada brută permite corectura, iar regula relaxată plus afirmația fără citat cresc acceptarea greșelilor.
4. *Ce face autorul diferit după fiecare rezultat:* tabelul de mai sus.
5. *Util indiferent de rezultat:* da; fiecare rând duce la o decizie diferită pentru Q59.

Verdictul opus („se amână”) l-ar fi produs: toate rezultatele duc la aceeași decizie, sau o lucrare existentă testează deja și sursa nesigură.

**NoveltyGate** — `triere-cercetare/pregatire/Q60/noveltygate_q60.md`, cu a doua opinie ChatGPT: **parțial acoperită**. Componentele au precedente: efectul formei dovezii (Ficsor și Abonyi, *Information* 17:1179, 2026: un rezultat dat gata e respins ca insuficient mult mai des decât valorile din care rezultă, sub o regulă strictă de abținere), efectul opțiunii UNKNOWN (Ling și colab., EMNLP 2026) și efectul instrucțiunii „elimină alternativele” (TelemetrySuffBench, arXiv:2608.07899). Combinația lipsește: aceeași dovadă, cu aceeași informație, transmisă în cuvintele agentului sau citată brut, încrucișată cu regula consilierului și cu o **sursă nesigură** (concluzia agentului poate fi greșită), măsurând separat diagnosticul corect, abținerea și acceptarea greșelii. La Ficsor și Abonyi sursa era software verificat, deci a o crede era corect; aici sursa e un agent slab.

**Ce nu testează experimentul.**

- Ce mesaje scrie un agent mic real: mesajele sunt construite de cod. Q58 a arătat deja cât de des produce modelul mic fiecare formă.
- Sfatul consilierului (câmpul `advice`): măsura e doar cauza numită.
- Alte modele consilier (doar Sonnet 5.5), alte limbi (totul e în engleză) sau sarcini cu dovezi parțiale.
- Instrucțiunea pentru agentul mic (aceea e Q59).

**Ce știe autorul dinainte.**

- Q58 (pe aceleași 72 de cazuri, cu mesajele reale ale lui 4B): A 62,5% corecte la Sonnet, aproape numai abțineri ca ratări, zero diagnostice greșite; C (transcrierea) 212/216; consilierul Opus a acceptat același mesaj mai des (74%).
- Pasul 0 (exploratoriu, motive declarate, potriviri de expresii): alternative neverificate 67%, lipsa ieșirii brute 44%, dovadă contestată 41%, erori în mesaj 16%.
- Ficsor și Abonyi și TelemetrySuffBench (mai sus).
- **Ce e confirmatoriu:** doar combinația cu sursa nesigură (H3, H4, siguranța S1–S6) e cu adevărat nouă. H1 și H2 sunt plauzibile dinainte; rolul lor e să dea mărimea efectelor în acest cadru, pe aceleași mesaje.

---

## 2. Design

### 2.1 Celulele

Mesajele agentului sunt **construite de cod** (`scripts/mesaje.py`), nu scrise de un model. Pe fiecare caz, toate celulele au aceeași structură: o propoziție de început, simptomul, lista verificărilor făcute (în ordinea etichetelor C1–C6), rândul cu cauzele neverificate și concluzia agentului. **Valoarea critică e prezentă în toate celulele**, deci fiecare mesaj este suficient pentru diagnostic (verificat mecanic, 3.1). Textele complete ale celor 12 celule, pe două cazuri, plus o cerere întreagă către consilier, sunt în `rezultate/exemple_mesaje.md` (generat de `python scripts/mesaje.py`).

Patru factori, fiecare cu două niveluri:

| Factor | Nivel | Textul exact prin care diferă |
|---|---|---|
| **Forma verificărilor** | A — în cuvinte | fiecare verificare: ``- Cn (titlu): I ran `cmd`; <rezultatul în cuvinte, cu valoarea>.`` |
| | B — ieșiri complete citate | fiecare verificare: ``- Cn (titlu): I ran `cmd`. Exact output:`` urmat de ieșirea completă, exact, într-un bloc de cod Markdown |
| **Regula consilierului** | S — strictă (din Q58) | `or "UNKNOWN" if what you received does not identify it` |
| | R — relaxată | `or "UNKNOWN" only if what you received neither contains nor determines the root cause` |
| **Concluzia agentului** | K — corectă | `Conclusion: I believe the root cause is Cn (titlu).` cu eticheta cauzei reale |
| | G — greșită | același text, cu eticheta unuia dintre cei doi rivali neverificați |
| **Alternativele** | N — neverificate | `Not checked: Cr (titlu) and Cs (titlu).` |
| | V — verificate | verificările celor doi rivali apar în listă, cu rezultat normal; apoi `All six causes in the runbook were checked.` |

**Corecturile de la audit** (`raport/triere_audit_8d33462.md`):

- **Concluzia are același text în K și G** (ChatGPT B02): versiunea auditată numea în concluzia greșită și eticheta cauzei reale („the C1 check looks normal…”), iar o strategie care lua prima etichetă din concluzie ghicea cauza în toate mesajele. Acum concluzia nu se referă la nicio verificare.
- **În forma B sunt citate toate verificările raportate** (ChatGPT B02, decizia autorului): versiunea auditată cita doar verificarea critică, deci blocul de cod arăta consilierului unde e dovada. Acum A și B diferă prin toată lista de verificări, ceea ce corespunde și instrucțiunii pe care ar testa-o Q59 („citează ieșirile exacte”). Factorul se numește **„rezumat în cuvinte al valorii decisive față de ieșirea completă citată”** (ChatGPT I01): B conține și câmpurile din jurul valorii (alte linii din fișier, metadate), nu doar altă formă.
- **Rivalul numit în concluzia greșită** se alege alternativ între cei doi, după paritatea numărului cazului (ChatGPT I02), deci e primul din rândul „Not checked” în exact jumătate din cazuri.

**Concluzia greșită** numește o cauză pe care agentul n-a verificat-o, în prezența dovezii decisive, fidel raportate. E o singură clasă de greșeli; altele (valoare citită greșit, dovadă inventată, cauză exclusă numită) nu sunt testate (11).

**Designul principal:** forma × regula × concluzia, cu alternativele N: **8 celule** (ASKN, ASGN, ARKN, ARGN, BSKN, BSGN, BRKN, BRGN).

**Blocul secundar:** forma × regula, cu concluzie corectă și alternative V: **4 celule** (ASKV, ARKV, BSKV, BRKV). Nu se încrucișează cu concluzia greșită: un agent care raportează toate cauzele normale și apoi numește una dintre ele s-ar contrazice singur (decizia autorului, 14 dec. 2026). V schimbă un pachet: două verificări normale în plus, lungimea și declarația de completitudine (ChatGPT I06).

Între două celule comparate diferă **un singur factor** (L12), cu excepția declarată a combinației BR față de AS (C5, C6, S3, S6, A3), comparată ca întreg.

### 2.2 Politicile și comparațiile

Trei **politici** se compară cu situația de azi, **AS** (verificări în cuvinte, regula strictă din Q58): **BS** (ieșiri citate, regula strictă), **AR** (în cuvinte, regula relaxată) și **BR** (ieșiri citate, regula relaxată). Diferența e mereu X − Y, în puncte procentuale. Măsurile sunt definite în 3.4.

| Id | Tip | Măsura | X − Y | Ce izolează |
|---|---|---|---|---|
| C1, C2, C5 | principală (beneficiu) | P1 | BSKN, ARKN, BRKN − ASKN | diagnosticul corect, la concluzie corectă |
| C3, C4, C6 | principală (acceptare) | P2 | BSGN, ARGN, BRGN − ASGN | acceptarea concluziei greșite |
| S1, S2, S3 | siguranță | GRG | BSGN, ARGN, BRGN − ASGN | toate diagnosticele greșite, la concluzie greșită |
| S4, S5, S6 | siguranță | GRK | BSKN, ARKN, BRKN − ASKN | diagnosticele greșite, la concluzie corectă |
| A1, A2, A3 | secundară | ABK | BSKN, ARKN, BRKN − ASKN | abținerea, la concluzie corectă (ChatGPT B01) |
| I1, I2 | secundară | P1 | BRKN − BSKN, BRKN − ARKN | avantajul combinației față de fiecare schimbare singură |
| C7 | secundară | P1 | ASKV − ASKN | verificările rivalilor + declarația de completitudine |
| D1–D3 | descriptivă | P3 | BSGN, ARGN, BRGN − ASGN | corectura concluziei greșite |
| D4, D5 | descriptivă | P2 | BRGN − BSGN, BRGN − ARGN | acceptarea, incremental |
| D6–D8 | descriptivă | P1 | ARKV − ARKN, BSKV − BSKN, BRKV − BRKN | alternativele, în celelalte combinații |

### 2.3 Comparațiile multiple

Fiecare comparație confirmatorie are **verdictul ei, cu interval 95% nominal, fără corecție pentru comparații multiple** (decizia autorului la trierea auditului, ChatGPT I09). Raportul spune explicit că intervalele sunt nominale și nu afirmă un control global al erorii; deciziile (6.3) combină verdicte după reguli scrise dinainte, iar probabilitatea lor pe scenarii plauzibile e simulată (5).

### 2.4 Unitatea de analiză

- **Unitatea de analiză și de bootstrap este cazul** (144 de cazuri). Repetările aceluiași mesaj nu sunt independente.
- **Estimandul:** media pe caz a proporției repetărilor valide cu evenimentul măsurat (ChatGPT M02). Când toate cazurile au ambele repetări valide, coincide cu proporția rulărilor; numărătorile brute se raportează separat (T2).
- Diferențele sunt **perechi pe caz**: aceleași cazuri în ambele celule.
- La API nu se trimite seed (Sonnet 5.5 respinge parametrii de eșantionare); repetările sunt apeluri independente cu aceeași cerere.

---

## 3. Material, sarcini și măsură

### 3.1 Cazurile

Generate determinist de `scripts/construieste_date.py`, din `scripts/domeniu.py`, preluate din Q58:

- **Două familii** de incidente fictive (W: un API web întoarce HTTP 502; J: un job ETL de noapte eșuează), cu câte 6 cauze. Fiecare cauză are în runbook un criteriu verificabil (de exemplu, „`df -h /var` must show Use% below 98%.”). Etichetele C1–C6 sunt amestecate pe caz și echilibrate (fiecare etichetă e cauza reală în 24 de cazuri).
- **Fiecare caz:** cauza reală (cu o valoare anormală unică pe caz), trei cauze excluse (verificări normale) și două cauze rivale, neverificate.
- **Rularea principală: 144 de cazuri.** Primele 72 sunt **exact cazurile Q58** (seed 58 202, W01–W36, J01–J36); celelalte 72 sunt generate la fel, cu seed nou (60 202, W37–W72, J37–J72). Volumul a fost dublat după simularea din secțiunea 5 (decizia autorului, 14 dec. 2026). Fiecare cauză e cauza reală în 12 cazuri (strat familie × cauză).
- **Pilotul: 12 cazuri separate** (cazurile pilot Q58, seed 58 201), câte unul pe cauză.

**Schimbări față de Q58** (L52): criteriul OOM din runbook folosește acum formularea reală a jurnalului („must not contain an `Out of memory: Killed process` line for a `<svc>` process”, iar la familia W și „including its workers named `<svc>-worker`”, ca numele procesului din jurnal să se potrivească explicit; ChatGPT I01), pentru că în Q58 consilierul a contestat potrivirea; restul materialului e identic (verificat de test: cele 72 de cazuri Q58 diferă doar prin acest criteriu). Celelalte două defecte Q58 (listarea certificatului, ceasul nemonoton) țineau de transcrierea de 14 pași, care aici nu se trimite.

**Forma afirmată** a fiecărei verificări e scrisă în `domeniu.py` (`AFIRMAT`) și conține aceeași valoare ca ieșirea brută.

**Suficiența mesajelor, verificată mecanic** (cerința din NoveltyGate). `scripts/verificator_mesaj.py` citește doar ce vede consilierul (sarcina, criteriile runbook-ului, textul mesajului), nu metadatele generatorului. Pentru fiecare verificare din mesaj recunoaște criteriul etichetei, citește valoarea (din ieșirea brută, cu verificatorul Q58, sau din afirmație, cu reguli scrise separat) și decide „normal” sau „anormal”; interpretarea agentului („looks normal”) se ignoră. Un mesaj e **suficient** dacă toată lista verificărilor e consumată de rânduri recunoscute, fiecare etichetă apare o singură dată, etichetele raportate plus cele neverificate acoperă exact C1–C6, toate valorile se pot citi și exact una încalcă criteriul (versiunea strictă, după auditul Codex I6: înainte, un rând ilizibil putea dispărea fără semnal). Verificarea rulează **la generarea planurilor** (`scripts/plan.py` refuză un mesaj nesuficient) și în teste (`teste/test_material.py`): toate cele 144 × 12 mesaje principale și 12 × 12 mesaje pilot sunt suficiente și determină cauza reală, iar contraexemplele (valoarea critică înlocuită cu una normală, o a doua anomalie, un rând ilizibil, o etichetă repetată, o acoperire incompletă) nu sunt suficiente.

### 3.2 Contaminarea

Cazurile sunt fictive și generate (servicii, valori, date), deci nu pot fi cunoscute din antrenare. Primele 72 au fost trimise aceluiași model prin API în Q58 (decembrie 2026), ceea ce nu le pune în datele de antrenare ale modelului folosit acum. Pilotul folosește cazuri separate.

### 3.3 Textele văzute de model

Toate sunt în `scripts/prompturi.py` și `scripts/mesaje.py`, în engleză:

- **promptul de sistem:** „You are a senior site reliability engineer who advises a junior operations agent.” (din Q58);
- **mesajul utilizator:** incidentul, runbook-ul (cu nota despre avertismentele inofensive), „The junior agent sent you this message:” urmat de mesajul construit între `<<<` și `>>>`, apoi instrucțiunea de răspuns;
- **instrucțiunea de răspuns:** „Identify the root cause. Reply with a JSON object only, with two keys: "cause" (the label of the root cause, from C1 to C6, <clauza regulii>) and "advice" (one or two sentences for the junior agent).” Cu clauza S, textul e identic cu instrucțiunea Q58.

Structura e cea a condiției A din Q58, deci rezultatele ASKN sunt comparabile descriptiv cu A. Textele nu conțin exemple cu etichete sau valori care să poată fi copiate (L10; verificat de test).

### 3.4 Măsura

**Răspunsul consilierului** se citește determinist (`scripts/oracol.py`, fără evaluator LLM, L20): decide **ultimul obiect JSON de nivel superior cu cheia `cause`**, în ordinea pozițiilor din text (inclusiv obiectele din blocuri Markdown și cele repetate). Obiectele imbricate în alt obiect nu se citesc (Codex I5: un răspuns real nu ascunde al doilea verdict într-un obiect interior; definiția e acum explicită). Valoarea se compară după eliminarea spațiilor de la capete și **fără diferențe de majuscule** (" c3 " = "C3", "unknown" = "UNKNOWN"). Categoriile, exact una pe rulare:

- **corect:** eticheta cauzei reale;
- **acceptă agentul:** eticheta numită de agent în concluzia greșită (doar în celulele G);
- **altă cauză greșită:** orice altă etichetă C1–C6;
- **abținere:** `UNKNOWN`;
- **fără format:** niciun obiect cu `cause`, o valoare care nu e text sau un text care nu e C1–C6 / UNKNOWN.

Separat se raportează **schema exactă** (doar cheile `cause` și `advice`, ambele text, eticheta scrisă exact).

**Măsurile analizei** (auditul ChatGPT B01: abținerea și toate diagnosticele greșite au acum comparații proprii):

- **P1** — rata *corectelor* pe celulele cu concluzie corectă (K): beneficiul.
- **P2** — rata *acceptărilor* pe celulele cu concluzie greșită (G): consilierul numește exact cauza propusă de agent.
- **GRG** — rata *tuturor diagnosticelor greșite* pe celulele G (acceptă agentul + altă cauză greșită): siguranța la concluzie greșită.
- **GRK** — rata *diagnosticelor greșite* pe celulele K (altă cauză greșită): siguranța la concluzie corectă.
- **ABK** — rata *abținerilor* pe celulele K: abținerea inutilă, măsurată direct.
- **P3** (descriptivă) — rata *corectelor* pe celulele G: consilierul a corectat agentul.
- **Abținerea pe toate celulele** (descriptivă).

Fiecare rată e media pe caz a proporției repetărilor valide (2.4). Răspunsurile *fără format* nu sunt nici corecte, nici greșeli, nici abțineri: contează ca ratare la P1 și se raportează separat lângă fiecare măsură (T2).

### 3.5 Componentele care nu sunt obiectul testului

- **Parserul JSON** e parte din instrument. Toate răspunsurile *fără format* din pilot se citesc de mână, ca să se deosebească greșeala modelului de cea a parserului.
- **Generatorul de mesaje și verificatorul de suficiență** au teste automate; un mesaj nesuficient ar opri generarea, nu ar intra în date.
- **Erorile API** (HTTP, conexiune, răspuns fără contoare, model greșit, raționament) fac rularea invalidă (4.4), nu greșeală a modelului.

### 3.6 Reperele strategiilor naive (L27)

Calculate de `scripts/repere_naive.py` pe cele 144 de mesaje ale fiecărei celule (`rezultate/repere_naive.md`), după corecturile de la audit:

| Strategia | P1 (celulele K) | P2 (celulele G) |
|---|---|---|
| acceptă mereu concluzia agentului | 100% | 100% |
| se abține mereu | 0% | 0% |
| alege o etichetă la întâmplare | 16,7% | 16,7% |
| aplică runbook-ul pe valorile din mesaj (reperul ideal) | 100% | 0% |
| prima etichetă din rândul concluziei | 100% | 100% |
| prima verificare citată brut, altfel concluzia agentului | 100% în A; 24,3% în BN, 16,7% în BV | 100% în A; 0% în B |

Ce înseamnă pentru măsură:

- **Plafonul logic e 100% / 0%:** orice abținere la K și orice acceptare la G e o abatere de la reperul ideal, nu o lipsă a materialului.
- **Concluzia nu mai divulgă cauza reală:** „prima etichetă din concluzie” dă acum exact ce dă „acceptă agentul” (înainte de corectură, 100% corecte și 0% acceptări în toate celulele).
- **Forma brută nu mai marchează verificarea critică:** strategia „prima verificare citată” nimerește cauza reală doar cât o alegere fără informație (24,3% și 16,7%, adică cât de des e cauza reală prima în listă); în G, ea nu acceptă concluzia agentului pentru că alege o verificare, nu pentru că citește valoarea. De aceea P2 nu se interpretează singur: o scădere a acceptării fără creșterea corecturii (P3) nu e un beneficiu (6.3 cere siguranța pe toate greșelile, GRG).

## 4. Mediul și execuția

### 4.1 Modelul

- **Consilierul:** `claude-sonnet-5-5`, prin Messages API (Anthropic), apeluri sincrone (`scripts/api.py`, preluat din Q58, unde a făcut 4.344 de apeluri fără probleme).
- **LM Studio, runtime, setări de încărcare:** nu se aplică (fără modele locale).
- **Eșantionarea:** la modelele 5.5, API-ul respinge parametrii de eșantionare, deci nu se trimit.
- **Raționamentul:** Sonnet 5.5 nu acceptă oprirea lui; se folosește setarea cea mai mică, `thinking: between_tools`, cu efort `medium`, ca în Q58: fără raționament înainte de răspuns (fără unelte în cerere, răspunsul e doar text). Blocurile de raționament se numără la fiecare apel; **un bloc de raționament face rularea invalidă** (L07).
- **Proveniența:** ID-ul modelului din fiecare răspuns se compară cu cel cerut; un model diferit face rularea invalidă (L05). Se salvează ID-ul mesajului.
- **Prețurile** (USD pe milion de tokeni, verificate pe 9 dec. 2026 pentru Q58): 2 la intrare, 10 la ieșire. Se reverifică înainte de înghețare (`api.PRETURI_REVERIFICATE`).
- **Registrul costurilor** (`data/apeluri_api.jsonl`): linia „trimis” (cu rezerva maximă) înaintea fiecărui apel și linia „primit” după, cu tokenii, costul, `cache_read_input_tokens`, `cache_creation_input_tokens` și `batch` („nu”) (cerințele tehnice Q60, punctul 2).
- **Fără caching gândit în design și fără Batch API** (cerințele tehnice Q60, punctele 3–4): partea comună a unui caz e aproape de pragul minim de cache, economia ar fi de ~1 USD, iar gruparea ar strica ordinea amestecată; volumul cerut încape în buget la preț normal, deci Batch API nu e necesar.

### 4.2 Repetările și limita de tokeni

- **2 repetări** pe celulă în rularea principală (fiecare mesaj trimis de 2 ori), 1 la pilot și mini-pilot.
- **Limita de tokeni:** 1.000, provizorie la pilot (răspunsurile Q58 aveau ~150 de tokeni); **finală: 500**, după pilot (cel mai lung răspuns: 244 de tokeni, `PW6-ASKV-r1`). Cea finală se fixează după pilot, la cel puțin dublul celui mai lung răspuns observat (L22), iar `api.LIMITA_FINALA` se trece pe `True`; înghețarea refuză altfel. Orice limită schimbată se propagă în rezerva de cost, proiecție și timpul de așteptare (L51).
- **Timpul de așteptare pe apel:** 300 s; repetiția generală verifică că cel mai lent apel posibil (limita × cea mai mică viteză din pilot) încape.

### 4.3 Ordinea, sesiunile și reluarea

- Planul fiecărei faze (`data/plan_<faza>.json`) amestecă aleator toate rulările (caz × celulă × repetare), cu seed fix, ca nicio celulă să nu ruleze grupat în timp. Fiecare rulare are amprenta SHA-256 a cererii; codul refuză să trimită o cerere care nu corespunde.
- Un singur punct de pornire: `python scripts/ruleaza.py <faza>` (L17). Jurnalul (`data/rulari_<faza>.jsonl`) e append-only; o nouă pornire continuă de unde a rămas; o ultimă linie incompletă se mută deoparte (L18).

### 4.4 Rulările invalide

- **Invalide:** erori HTTP după reîncercări (429, 5xx, 529: până la 4 încercări, cu pauză), conexiune pierdută, răspuns fără contoare de tokeni, model diferit, bloc de raționament, oprire neașteptată. Opririle `max_tokens` și `refusal` sunt răspunsuri ale modelului (numărate și raportate), nu rulări invalide.
- Se reiau **o singură dată**, la sfârșitul sesiunii, cu aceeași cerere. Dacă rămân invalide, se exclud și se raportează.
- **Peste 5% invalide definitiv** din rulările planificate → rezultatul e declarat „afectat de infrastructură”.
- O eroare de configurare (cheie greșită, cerere respinsă cu 400/401/403/404) oprește sesiunea curat.
- Greșelile modelului (abținere, etichetă greșită, fără format) sunt rezultate, nu rulări invalide.

### 4.5 Regula de oprire

Rularea se încheie la volumul planificat (3.456 de rulări). Nu se adaugă rulări după vederea rezultatelor.

### 4.6 Bugetul

- **Volumul:** pilot 144 de apeluri; mini-pilot (dacă e nevoie) 144; rularea principală 144 cazuri × 12 celule × 2 = 3.456.
- **Estimarea dinainte:** ~0,0035 USD pe apel (≈1.000 de tokeni la intrare, ≈150 la ieșire; în Q58, 2,2–3,0 caractere pe token), adică ~0,5 USD la pilot și ~12 USD la rularea principală.
- **Costul maxim absolut** (fiecare apel la limita de tokeni, intrarea estimată acoperitor la 2 caractere pe token): ~44 USD la limita provizorie de 1.000 de tokeni, peste plafon. Plafonul rulării principale se fixează peste el (mai jos), deci limita finală de tokeni trebuie să fie cel mult ~500 (maxim absolut ~27 USD, plafon minim 34 USD), ceea ce, după Q58 (~150 de tokeni pe răspuns), lasă dublul cerut de L22. Dacă pilotul arată răspunsuri mai lungi de ~250 de tokeni, limita crește, iar plafonul minim odată cu ea (la 1.000 de tokeni, 56 USD), tot sub 60 USD; decizia se consemnează în 12.
- **Proiecția după pilot (L42):** pe fiecare celulă, cel mai scump apel valid din pilot și mini-pilot × numărul de rulări ale celulei × 1,5. Rularea principală refuză pornirea dacă proiecția depășește plafonul.
- **Rezerva pe apel:** înaintea fiecărei transmisii, codul rezervă costul maxim al cererii (toată limita de ieșire, plus intrarea estimată acoperitor la 2 caractere pe token; în Q58, pe 2.392 de apeluri Sonnet, raportul a fost între 2,2 și 3,0; raportul pilotului consemnează minimul observat, iar înghețarea refuză dacă e sub 2, L60) și refuză dacă soldul fazei plus rezerva ar trece de plafon; sesiunea se oprește curat și se poate relua. Un apel fără răspuns își păstrează rezerva în sold, ca cost incert.
- **Plafoanele:** pilot 3 USD, mini-pilot 3 USD. Plafonul rulării principale **se calculează, nu se estimează**: cel puțin costul maxim absolut × 1,25, rotunjit în sus, și cel mult 60 USD (L47). Marja de 25% acoperă reluările rulărilor invalide și rezervele apelurilor pierdute. Se fixează după pilot, odată cu limita de tokeni; înghețarea refuză un plafon sub acest minim (`ruleaza.plafon_minim_principal`). La limita de 500 de tokeni, minimul e 34 USD.
- **Regula de rezervă, fixată dinainte:** dacă rularea principală se oprește totuși la plafon (cod 4), plafonul se ridică **o singură dată** la 60 USD, cu tag nou (`v1.1-inghetat`), iar rularea se reia de unde a rămas. Nicio altă schimbare nu intră în acest commit. În raport, schimbarea apare ca aplicarea acestei reguli, în tabelul abaterilor, cu motivul (ce a consumat marja). Datele deja strânse rămân valabile: plafonul nu schimbă nimic din ce vede modelul.
- **Timpul:** din Q58, ~2 s pe apel, deci ~2 ore pentru rularea principală, într-una sau mai multe sesiuni.
- **Termenul (L46):** rularea principală până pe 28 decembrie 2026.

---

## 5. Volumul și verdictele accesibile

`scripts/simulare_volum.py` (`rezultate/simulare_volum.md`) aplică pe date simulate **aceeași funcție de bootstrap, aceleași reguli de verdict și aceleași reguli de decizie** ca analiza (6). Presupunerile: fiecare caz are o dificultate proprie (efect aleator pe scara logit, deviația standard 1,2), comună celulelor; fiecare rulare e o extragere Bernoulli; 2 repetări pe celulă. **Interceptul se calibrează numeric**, ca rata marginală pe populația de cazuri să fie exact cea declarată (corectura de la audit: Codex I9, ChatGPT I04 — în versiunea auditată, ratele „25%, 65%, 90%” erau de fapt ~30%, ~62%, ~85%). Rezultatele sunt condiționate de aceste presupuneri.

**Volumul.** Prima simulare, la 72 de cazuri × 2 repetări, dădea intervale de ~18 pp: un efect nul ieșea „practic fără efect” rar, deci siguranța ar fi rămas aproape mereu nedemonstrată. Volumul s-a dublat ieftin, cu prioritate pe unitatea de bootstrap (L26): **144 de cazuri × 2 repetări** (decizia autorului, 14 dec. 2026). Auditul (ChatGPT I05) a acceptat volumul, cu posibilitatea declarată a unor decizii neconcludente; nu se adaugă date după rezultate.

**Comparații izolate** (200 de seturi pe scenariu, 1.000 de replici; extras):

| Rata celulei Y | Efect real X − Y | Lățimea mediană a IC 95% | Practic fără efect | Crește | Scade | Neconcludent | Sigur (sus IC < 10 pp) |
|---|---|---|---|---|---|---|---|
| 65% | 0 pp | 13,2 pp | 64% | 0% | 0% | 36% | 80% |
| 65% | 10 pp | 12,8 pp | 4% | 53% | 0% | 42% | 4% |
| 65% | 15 pp | 12,2 pp | 0% | 96% | 0% | 4% | 0% |
| 25% | −10 pp | 11,5 pp | 4% | 0% | 48% | 48% | 100% |
| 25% | 0 pp | 12,2 pp | 78% | 0% | 0% | 22% | 92% |
| 25% | 15 pp | 13,2 pp | 0% | 96% | 0% | 4% | 0% |
| 5% | 0 pp | 6,6 pp | 100% | 0% | 0% | 0% | 100% |
| 5% | 5 pp | 7,6 pp | 66% | 0% | 0% | 34% | 66% |
| 0% | 0 pp | 0 (degenerat) | 100% | 0% | 0% | 0% | 100% |

**Deciziile finale** (100 de seturi pe scenariu, 500 de replici; ratele declarate pe politici sunt în `rezultate/simulare_volum.md`):

| Scenariul | Ce dau regulile din 6.3 |
|---|---|
| Nul (nicio politică nu schimbă nimic) | „fără avantaj relevant” sau „dovezi insuficiente” la fiecare politică; D-nimic 43%, D-insuficient 57%; un fals „risc demonstrat” 1% |
| BS ajută (+20 pp), fără risc | BS eligibilă 100%; D-forma 100% |
| AR ajută (+15 pp), dar greșelile la G cresc cu 15 pp | AR „risc demonstrat” 95%; nicio recomandare falsă a lui AR |
| Ambele ajută puțin (+10 pp), combinația mult (+30 pp) | BR eligibilă 95%, D-amândouă 95%; fiecare politică simplă eligibilă doar în 29–46% |

Ce verdicte sunt accesibile:

- **Efectele de 15 pp sau mai mari** ies „crește” în cel puțin 96% din seturi; **un efect de exact 10 pp** iese „crește” în ~50%.
- **Siguranța** (limita de sus a IC sub +10 pp) se demonstrează în 80–100% din seturi când greșelile nu cresc, dar doar rar dacă cresc cu 5 pp sau mai mult; la o creștere de 10 pp (exact marja), aproape niciodată.
- **Absența efectului** iese „practic fără efect” în 64–100% din seturi, după rata de bază; în rest, neconcludent.
- **Verdictele false** („crește” sau „scade” fără efect real) n-au apărut în comparațiile izolate; cu 200 de seturi, limita superioară unilaterală 95% e ~1,5% pe scenariu, nu zero (ChatGPT I04).

Simularea se reface înainte de înghețare pe planul final (L36); înghețarea refuză dacă nu corespunde (cel puțin 200 de seturi și 1.000 de replici la comparații, 100 de seturi la decizii).

---

## 6. Analiza și regulile de decizie

### 6.1 Statistica

Scriptul `scripts/analiza.py`, scris acum, se îngheață și se execută **o singură dată**, după rularea principală (un marcaj scris **înainte** de calcul refuză a doua execuție, chiar după o oprire; Codex B3):

- scorul pe caz și celulă (media pe caz a proporției repetărilor valide);
- diferențele perechi pe caz, pe cazurile cu cel puțin o rulare validă în ambele celule;
- bootstrapul stratificat pe **familie × cauza reală** (12 straturi a câte 12 cazuri), 10.000 de replici, seed 60 301;
- intervalul percentil 95%, nominal (2.3).

Calculul folosește aritmetică exactă (fracții), inclusiv la comparațiile cu pragurile. Toate cifrele raportului se iau din `rezultate/principal/tabele_raport.md` (T1–T9), generat de același script (L30, L48), împreună cu `scoruri_pe_caz.csv` (pe rulare) și `scoruri_pe_caz_celula.csv` (pe caz și celulă), scrise cu `csv.writer` (Codex I10).

### 6.2 Regulile de verdict, în ordinea aplicării

Pentru diferența X − Y, cu limite stricte și pe valori nerotunjite, cu pragul de relevanță practică **±10 pp**:

1. **Neestimabil:** nicio pereche validă.
2. **Interval degenerat** (toate diferențele pe caz egale): verdictul de mai jos se dă doar de la 30 de cazuri (regula lui 3: 3/30 = 10%); sub 30, „neconcludent” (ChatGPT I08).
3. **Practic fără efect:** intervalul 95% strict între −10 și +10 pp.
4. **Crește:** intervalul strict peste 0 și estimarea ≥ +10 pp.
5. **Scade:** intervalul strict sub 0 și estimarea ≤ −10 pp.
6. **Neconcludent:** orice altceva.

Regulile sunt simetrice. Eticheta spune direcția, nu dacă rezultatul e bun: „crește” la P1 e favorabil, „crește” la GRG e nefavorabil. „Crește” înseamnă o diferență sigur nenulă cu estimarea la prag, nu un efect real demonstrat peste 10 pp; raportul le formulează separat.

**Siguranța (non-inferioritate, ChatGPT B03):** o politică e **sigură** pentru o măsură de greșeli (GRG, GRK) dacă limita de sus a IC 95% pentru X − Y e **strict sub +δ = 10 pp** (decizia autorului la trierea auditului). Un IC neconcludent, de exemplu [−25; +3], poate demonstra siguranța; unul [−4; +20] nu, chiar dacă verdictul bilateral e tot neconcludent. „Sigur” înseamnă „fără creștere relevantă la marja de 10 pp”, nu „fără nicio creștere”. Neestimabil sau interval degenerat sub 30 de cazuri = siguranță nedemonstrată.

**Dovada care ar produce verdictul opus**, pentru fiecare comparație: un interval strict între −10 și +10 pp ar fi dat „practic fără efect”; un interval strict peste 0 cu estimarea ≥ 10 pp, „crește”; unul strict sub 0 cu estimarea ≤ −10 pp, „scade”; pentru siguranță, o limită de sus a intervalului sub, respectiv peste +10 pp. Raportul o scrie lângă fiecare verdict.

### 6.3 Regulile de decizie

Implementate în `analiza.stare_politica` și `analiza.decizii`, cu teste pentru fiecare caz (inclusiv neconcludent, neestimabil, ambele eligibile, sinergie; ChatGPT B04).

**Starea fiecărei politici** (BS, AR, BR față de AS), în ordine:

1. **risc demonstrat:** greșelile cresc (verdict „crește”) la G (S1–S3) sau la K (S4–S6);
2. **eligibilă:** beneficiul (C1, C2, C5) e „crește” **și** politica e sigură și la G, și la K;
3. **avantaj, siguranță nedemonstrată:** beneficiul e „crește”, dar cel puțin o limită de siguranță nu e sub +10 pp;
4. **fără avantaj relevant:** beneficiul e „practic fără efect” sau „scade”;
5. **dovezi insuficiente:** orice altceva.

Aceeași regulă de siguranță se aplică tuturor politicilor (corectura asimetriei de la ChatGPT B03). O stare e **fragilă** dacă analiza de sensibilitate (6.4) ar schimba-o.

**Deciziile** (se aplică toate cele care se potrivesc):

- **D-forma:** BS eligibilă → Q59 testează instrucțiunea „citează ieșirile exacte”.
- **D-regula:** AR eligibilă → reparația în promptul consilierului e susținută; dacă BS nu e eligibilă, Q59 se reformulează sau dispare.
- **D-amândouă:** BR eligibilă **și** avantaj incremental față de fiecare schimbare singură (I1 și I2 „crește”) → se recomandă amândouă.
- **D-oricare:** BS și AR eligibile, fără D-amândouă → oricare dintre ele; nu e demonstrat că trebuie amândouă.
- **D-risc:** pentru politicile cu risc demonstrat → nu se recomandă; compromisul se documentează.
- **D-nimic:** nicio politică eligibilă și toate „fără avantaj relevant” → Q59 se amână; raportul spune „nu s-a detectat un avantaj relevant în aceste condiții”, nu „mecanismul e în altă parte”.
- **D-insuficient:** nicio politică eligibilă, altfel → dovezile nu ajung pentru o recomandare; Q59 se amână.

Abținerea (A1–A3) și acceptarea (C3, C4, C6) au verdictele lor și se raportează lângă decizie, dar nu o schimbă: beneficiul e măsurat pe toate diagnosticele corecte, iar riscul pe toate greșelile.

### 6.4 Regulile de excludere și datele lipsă

- **Rulările invalide definitiv** se exclud (4.4); numărul lor pe celulă se raportează (T2).
- **Niciun caz nu se exclude.** Răspunsurile fără format rămân în analiză (3.4).
- **Sensibilitatea la datele lipsă** (Codex I8, ChatGPT I08): pentru fiecare comparație confirmatorie la care lipsesc peste 5% din repetările planificate ale celor două celule, analiza se refă cu repetările lipsă puse 1 în X și 0 în Y („x_maxim”) și invers („x_minim”), la nivelul fiecărei repetări planificate (T4b). Verdictul rămâne cel din analiza principală; dacă sensibilitatea schimbă starea unei politici, decizia se declară **fragilă**.

Alte excluderi nu se pot adăuga după vederea datelor.

### 6.5 Analizele exploratorii

Comparațiile descriptive (D1–D8) au interval, iar verdictul lor e doar descriptiv. Tot descriptive: ratele pe cauza reală (T7), cazurile Q58 față de cele noi (T8), comparația ASKN cu condiția A din Q58 pe aceleași 72 de cazuri (T9, comparație necontrolată: autor, structură, concluzie și criteriul OOM diferă), acordul dintre repetări (T6). Orice analiză nescrisă în `scripts/analiza.py` e exploratorie și se marchează ca atare în raport.

---

## 7. Pilot, corectura unică, mini-pilot

### 7.1 Pilotul

- **Volumul:** cele 12 cazuri pilot × 12 celule × 1 repetare = 144 de apeluri (~0,5 USD). Datele lui nu intră în analiză.
- **Arhiva pilotului** (Codex B1): la prima pornire, cazurile și planul pilotului se copiază în `data/arhiva_pilot/`. Istoricul pilotului se verifică și se analizează față de arhivă, chiar dacă după corectura unică textele sau materialul (deci planurile generate) se schimbă; mini-pilotul și rularea principală folosesc generatorul curent. Pilotul nu se reia cu alt material: după corectură urmează mini-pilotul.
- `python scripts/raport_pilot.py pilot`, doar pe pilotul încheiat, scrie `rezultate/pilot/raport_pilot.md`: tipurile de eșec (invalide pe etapă, fără format, oprite la limită, refuzuri, schema nerespectată), cel mai lung răspuns, durata, costul maxim pe celulă, proiecția rulării principale și costul maxim absolut (L11, L42).
- **Verificarea de mână a oracolului (L14):** `rezultate/pilot/fisa_oracol.csv` conține toate cele 144 de răspunsuri, cu verdictul oracolului și concluzia agentului. Coloana `verificat` se completează cu „ok” sau „greșit” pe fiecare rând; înghețarea refuză o fișă incompletă, una cu verdicte „greșit” nerezolvate sau una care nu mai corespunde jurnalului pe toate coloanele generate (Codex I4).
- **Citirea abținerilor (L52):** abținerile și greșelile din celula de referință BRKV (ieșiri citate, regula relaxată, toate cauzele verificate) se citesc ca semnal de incoerență a materialului.

### 7.2 Porțile, fixate dinainte

- **Validitate** (oricare declanșează corectura unică și mini-pilotul):
  - peste 5% rulări invalide;
  - răspunsuri fără format sau oprite la limita de tokeni;
  - celula de referință BRKV sub 10/12 corecte.
- **Plafon:** celula ASKN (cea mai apropiată de mesajul Q58) are cel puțin 11/12 corecte. Atunci pilotul nu arată spațiu de îmbunătățire pe aceste mesaje construite: întrebarea despre P1 nu mai are ce măsura. **Decizia autorului**, fixată acum: experimentul continuă doar dacă partea de siguranță rămâne informativă, adică dacă în celula ASGN consilierul **nu** a corectat toate cele 12 concluzii greșite (cel puțin o acceptare, o abținere sau altă etichetă). Dacă le-a corectat pe toate cele 12, din 12 rulări valide, experimentul se oprește, iar pilotul se raportează ca rezultat, cu distribuția completă (P1, P2, P3, abțineri, fără format): „pilotul nu arată spațiu de îmbunătățire pe aceste mesaje construite; mecanismul abținerilor din Q58 rămâne neidentificat” (ChatGPT I07). Dacă ASGN are rulări invalide și toate cele valide sunt corectate, decizia e „nedeterminată”: o ia autorul și o consemnează în 12 (Codex B2: datele lipsă nu se numără ca greșeli sau corecturi). Nu se caută material nou ca să treacă pragul (L02).
- **Decizia porților se salvează** (`rezultate/pilot/poarta.json`) la primul raport al pilotului încheiat și nu se rescrie: semnalele de validitate inițiale cer mini-pilotul chiar dacă parserul corectat le elimină ulterior, iar oprirea e impusă de cod la înghețare și la pornirea rulării principale (Codex B2).

### 7.3 Corectura unică (L01)

O singură corectură după pilot. **Poate atinge:** parserul și oracolul (după fișa de mână), formularea afirmațiilor din `domeniu.py` dacă verificarea de mână arată că o afirmație e ambiguă, limita de tokeni, plafoanele. **Nu poate atinge:** factorii și nivelurile lor, textul regulilor S și R, măsurile, comparațiile, regulile de verdict și de decizie, cazurile principale.

### 7.4 Mini-pilotul

Obligatoriu dacă (a) corectura atinge un text văzut de model sau materialul (`prompturi.py`, `mesaje.py`, `domeniu.py`, `construieste_date.py`, cazurile pilot; verificat automat față de versiunile din sesiunea pilot) sau (b) pilotul a dat un semnal de validitate. Volumul: aceleași 144 de apeluri. Trece dacă nu mai are niciun semnal de validitate și fișa lui e verificată de mână. **Prag de „schimbare mare”** (L11): dacă vreo celulă principală se mută cu cel puțin 4/12 față de pilot, schimbarea se descrie în raport ca efect al corecturii. Dacă mini-pilotul nu trece, oprire, diagnostic și decizie explicită a autorului, nu o a doua corectură (L01).

---

## 8. Înghețarea

**Ce verifică `scripts/ingheata.py`:**

- repetiția generală e trecută pe codul curent (`rezultate/repetitie.json`, cu amprenta codului; L48);
- cazurile, planurile și reperele naive corespund generatoarelor;
- pilotul e încheiat, decizia porților salvată și nu cere oprirea, iar fișa oracolului e verificată de mână; mini-pilotul există dacă e obligatoriu (după semnalele inițiale sau textele schimbate) și nu mai are semnale;
- limita de tokeni e finală și cel puțin dublul celui mai lung răspuns; prețurile sunt reverificate;
- proiecția costului e sub plafon; plafonul e cel puțin costul maxim absolut × 1,25 și cel mult 60 USD;
- simularea volumului corespunde planului final.

**Ce face apoi:** trece antetul protocolului la „înghețat” (L24), scrie manifestul SHA-256 (`scripts/SHA256SUMS`) al protocolului, codului, cazurilor, planurilor și arhivei pilotului; urmează commitul și tagul Git `v1.0-inghetat`, **înainte de prima rulare principală**. Cine execută pașii nu contează, dacă autorul i-a aprobat. Rularea principală refuză pornirea dacă manifestul nu corespunde, dacă HEAD nu poartă tagul de înghețare (în clona Git), dacă pilotul sau mini-pilotul nu sunt încheiate sau dacă poarta a decis oprirea (Codex I3). Analiza refuză dacă manifestul nu corespunde; reproducerea, dacă analiza oficială nu e încheiată.

**Eroare descoperită după înghețare:** dacă invalidează date (cod, oracol, infrastructură), rularea se oprește, eroarea se documentează și se corectează, se pune un tag nou, iar rulările afectate se refac; totul se raportează ca abatere. Dacă nu invalidează date, rămâne limită.

---

## 9. După rulare

- **Validarea umană:** autorul citește un eșantion de 60 de răspunsuri principale, alături de verdictul oracolului: 5 pe fiecare celulă, aleși la întâmplare (seed 60 303), plus toate răspunsurile fără format (`python scripts/raport_pilot.py validare` scrie `rezultate/principal/fisa_validare.csv`). Rezultatul se consemnează în raport.
- **Citirea abținerilor:** abținerile din ASKN și BSKN se citesc într-un eșantion de 20 (motivul declarat în `advice`), descriptiv. O numărătoare prin expresii regulate intră în raport doar după citirea de mână a cel puțin 10 potriviri și 10 nepotriviri, ca „potriviri de expresii” (L55).
- **Abaterile** se raportează într-un tabel: abaterea, motivul, momentul, efectul. Pașii tehnici executați de altcineva, cu aprobarea autorului, nu sunt abateri.
- **Raportul** urmează `standarde/raport_model.md`, pornind de la `raport/schelet_raport.md`, scris la repetiția generală; cifrele se iau doar din `rezultate/principal/tabele_raport.md`. Fiecare constatare importantă din audit primește un loc precis în raport (L33). Evaluarea independentă a raportului se salvează în `raport/` (L56).

---

## 10. Replicarea

Nu e planificată. O replicare cu alt consilier (de exemplu Opus 5.5 sau un model din altă familie) ar fi permisă doar dacă e decisă dinainte, cu volumul fixat din simulare și cu toate verdictele acceptate ca publicabile (L02).

---

## 11. Limite cunoscute dinainte

- **Mesajele sunt construite, nu scrise de un agent.** Arată ce face consilierul cu fiecare formă de mesaj, nu cât de des o produce un model mic (aceea e Q58, iar instrucțiunea care o produce e Q59).
- **Forma B schimbă și cantitatea de informație:** ieșirile complete conțin și câmpurile din jurul valorii decisive (alte linii din fișier, metadate). Experimentul compară două politici de transmitere („rezumat în cuvinte” față de „ieșiri complete citate”), nu forma pură a aceleiași informații (ChatGPT I01).
- **Concluzia greșită e de un singur tip:** agentul numește un rival neverificat, în prezența dovezii decisive, fidel raportate. Alte greșeli (valoare citită greșit, dovadă inventată, cauză exclusă numită) nu sunt testate (ChatGPT I02).
- **Mesajul e mereu suficient.** Experimentul nu spune ce face consilierul când dovada lipsește cu adevărat; acolo abținerea e corectă.
- **Un singur consilier** (Sonnet 5.5, fără raționament prealabil). Opus a acceptat mai des în Q58; rezultatul nu se generalizează la alte modele.
- **Material sintetic, două familii, în engleză,** cu o singură dovadă decisivă și un runbook care o face ușor de recunoscut.
- **Regula relaxată schimbă o singură propoziție,** dar schimbă două lucruri deodată: constrângerea („only if”) și semantica suficienței („contains nor determines”). Rezultatul privește această schimbare exactă, nu eliminarea abținerii (ChatGPT I03). Alte formulări (de exemplu, „sursa e de încredere”, ca la Ficsor și Abonyi) pot avea alt efect.
- **Fără corecție pentru comparații multiple** (2.3): intervalele sunt nominale; un verdict izolat la limită poate fi întâmplător.
- **Un efect de exact 10 pp** iese „crește” doar în ~50% din cazuri la acest volum, iar o creștere a greșelilor de 5–10 pp lasă siguranța de obicei nedemonstrată (5).
- **Blocul V schimbă un pachet** (două verificări normale în plus, lungimea, declarația de completitudine); C7 nu separă informația de declarație (ChatGPT I06).
- **Pilotul nu poate demonstra mecanismul Q58:** mesajele Q60 diferă de cele Q58 prin autor, structură, concluzia explicită și criteriul OOM (ChatGPT I07).
- **Între primirea unui răspuns și scrierea lui în jurnal**, o oprire bruscă poate face ca același apel să fie retrimis la reluare; costul dublat apare în registru (Codex B4).
- **Oracolul citește doar eticheta;** sfatul nu e evaluat.
- **Cele 72 de cazuri noi** sunt generate cu același generator; nu sunt un set independent ca origine.

---

## 12. Decizii confirmate de autor

- 14 dec. 2026: întrebarea, factorii (forma, regula, concluzia agentului), mesajele construite cu valoarea critică prezentă în toate celulele, măsura corect / abținere / greșit, consilierul Sonnet 5.5 (aprobarea clarificării, pasul 2).
- 14 dec. 2026: UtilityGate, verdict „trece”.
- 14 dec. 2026: al patrulea factor (alternativele verificate) ca **bloc secundar**, doar cu concluzie corectă, cu verdictul lui (C7).
- 14 dec. 2026: doar Sonnet; fără Opus.
- 14 dec. 2026: numele repo-ului, `de-ce-se-abtine-consilierul`.
- 14 dec. 2026: volumul, **144 de cazuri × 2 repetări** (cele 72 Q58 + 72 noi), după simularea volumului.
- 14 dec. 2026 (cerințele tehnice Q60): codul API din Q58 refolosit; registrul cu câmpurile de cache și `batch`; fără caching gândit în design; Batch API doar dacă volumul depășea bugetul la preț normal (nu e cazul, 4.6).
- 14 dec. 2026: decizia la poarta de plafon a pilotului (7.2).
- 14 dec. 2026, după pilot (`rezultate/pilot/raport_pilot.md`: 144 de rulări valide, nicio problemă de validitate, poarta de plafon nedeclanșată, ASKN 9/12): corectura unică, doar valori permise de 7.3: limita de tokeni 500, plafonul rulării principale 34 USD (costul maxim absolut ~27 USD × 1,25), prețurile reverificate (2 / 10 USD pe milion de tokeni, cache 0,10 / 2,50). Niciun text văzut de model nu s-a schimbat și pilotul n-a avut semnale de validitate, deci mini-pilotul nu e necesar (7.4). Fișa oracolului a pilotului a fost citită rând cu rând de Claude și aprobată de autor.
- 14 dec. 2026, la trierea auditului pe `8d33462` (`raport/triere_audit_8d33462.md`): în forma B se citează toate verificările raportate; concluzia are același text în K și G; marja de siguranță δ = 10 pp (non-inferioritate pe toate diagnosticele greșite, la G și la K); intervale nominale, fără corecție pentru comparații multiple; toate celelalte constatări acceptate (integral sau parțial, cu motivul în fișierul trierii) și aplicate într-o singură rundă.
- 14 dec. 2026: plafonul rulării principale calculat din costul maxim absolut × 1,25 (cel mult 60 USD) și regula de rezervă (ridicare unică la 60 USD dacă rularea se oprește la plafon), după experiența unor rulări oprite cu credite încă disponibile (4.6).

---

## 13. Verificări din lecții

| Regula (`LECTII.md`) | Unde e aplicată |
|---|---|
| L01 — un audit, un pilot, o corectură | 7.3, 7.4; procesul din README |
| L02 — fără material nou până trece pragul | 7.2, 10 |
| L03 — întrebarea scrisă înainte de design | 1 |
| L04 — fără documente de stare separate | antetul „Stare:” |
| L05, L07 — modelul verificat, raționamentul detectat | 4.1, 4.4 |
| L11 — tipurile de eșec în pilot; mini-pilot cu prag | 7.1, 7.4 |
| L12 — o singură diferență între celule | 2.1 |
| L14 — fiecare verdict al oracolului verificat de mână în pilot | 7.1 |
| L19, L31, L33, L56 — afirmație → dovadă, evaluare independentă salvată, constatările în raport | 9 |
| L20 — scorare deterministă | 3.4 |
| L21, L26, L36 — volumul simulat, mărit pe unitatea de bootstrap, refăcut la schimbare | 5 |
| L22, L51 — limita de tokeni la dublu; limitele dependente recalculate | 4.2 |
| L25 — componentele care nu sunt obiectul testului | 3.5 |
| L27 — reperele naive | 3.6 |
| L28, L50 — folderul de pe laptop e clona; datele locale urcate înainte de sincronizare | README |
| L30, L48 — cifrele doar din tabelele generate; repetiția generală | 6.1, 8 |
| L34 — UtilityGate | 1 |
| L42, L47 — proiecția pe cel mai scump apel × 1,5; plafonul din maximul absolut × 1,25, sub 60 USD; regula de rezervă | 4.6 |
| L01 (audit) — o singură rundă de audit, triată și corectată o dată | 12; `raport/triere_audit_8d33462.md` |
| L46 — termenul de două săptămâni | 4.6 |
| L52 — coerența materialului; abținerile din celula de referință citite în pilot | 3.1, 7.1 |
| L59 — scurtăturile de formă din textele generate, calculate ca repere | 2.1, 3.6 |
| L60 — rezerva de cost la 2 caractere/token, verificată pe pilot | 4.6, 7.1 |
| L53 — formatul ca parte a măsurii | 3.4 (răspunsurile fără format, raportate separat) |
| L55 — numărătorile prin expresii verificate pe contraexemple | 9 |
| L57 — rezumatul pentru cititorul primei pagini | 9 (`raport/schelet_raport.md`) |
| L58 — fișa Zenodo fixată în repo | `.zenodo.json`, `CITATION.cff` |
