# Protocol — De ce se abține consilierul? (Q60)

**Stare:** proiect, înainte de audit.

Experimentul Q60 din `triere-cercetare`, continuarea lui Q58 ([`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic), DOI [10.5281/zenodo.25166753](https://doi.org/10.5281/zenodo.25166753)). Protocolul urmează `standarde/protocol_model.md`. Regulile tehnice pentru cod sunt în `standarde/cerinte_cod.md` și se verifică prin teste automate (`teste/`), deci nu se repetă aici. Până la înghețare, acest document este un proiect de preînregistrare.

---

## 1. Întrebarea

**Întrebarea.** Când un consilier mare primește concluzia unui agent mic, ce reduce abținerile inutile fără să-l facă să accepte concluziile greșite ale agentului: forma dovezii, regula de abținere a consilierului sau amândouă?

**De unde vine.** În Q58, consilierul Claude Sonnet 5.5 s-a abținut (`UNKNOWN`) la 80 din 216 mesaje scrise de agentul local Qwen3.5 4B, deși valoarea decisivă apărea în aproape toate mesajele. Din transcrierea completă, același consilier a găsit cauza în 212 din 216 cazuri. Q58 compara însă canale întregi, deci nu putea spune de ce (raportul Q58, 7.1 și 7.3; evaluarea independentă, C01). Citirea exploratorie a motivelor declarate (`triere-cercetare/pregatire/Q60/citire_abtineri_q58.md`) amestecă patru explicații: alternativele neverificate, lipsa ieșirii brute, dovada contestată și erorile din mesaj.

**Ipotezele.**

- *Principale (confirmatorii):*
  - **H1 (forma):** cu regula strictă, dovada citată brut crește rata diagnosticelor corecte față de aceeași dovadă afirmată în cuvinte (comparația C1);
  - **H2 (regula):** cu dovada afirmată, regula relaxată crește rata diagnosticelor corecte față de regula strictă (C2);
  - **H3 (forma, siguranța):** cu regula strictă, dovada citată brut scade acceptarea concluziilor greșite ale agentului (C3);
  - **H4 (regula, siguranța):** cu dovada afirmată, regula relaxată crește acceptarea concluziilor greșite (C4).
- *Secundare (confirmatorii, fiecare cu verdictul ei):* efectul regulii când dovada e brută, asupra diagnosticelor corecte (C5) și asupra acceptării greșelilor (C6); efectul raportării tuturor cauzelor ca verificate (C7, blocul secundar).
- *Exploratorii:* restul comparațiilor din 2.2, ratele pe cauză, acordul dintre repetări.

**Ce rezultat ar susține fiecare răspuns și ce decizie s-ar schimba** (tabelul UtilityGate, aprobat de autor pe 14 dec. 2026; regulile exacte sunt în 6.3):

| Rezultat | Decizia |
|---|---|
| Dovada brută reduce abținerile, fără acceptări în plus ale concluziilor greșite | Q59 testează instrucțiunea „citează ieșirile exacte” pentru agentul mic |
| Regula relaxată reduce abținerile, fără acceptări în plus | Reparația e în promptul consilierului; Q59 se reformulează sau dispare |
| Regula relaxată crește acceptarea concluziilor greșite | Regulă strictă + dovadă brută; compromisul se documentează |
| Nimic nu reduce abținerile | Mecanismul e în altă parte; Q59 se amână |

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
- **Ce e confirmatoriu:** doar combinația cu sursa nesigură (H3, H4, C6) e cu adevărat nouă. H1 și H2 sunt plauzibile dinainte; rolul lor e să dea mărimea efectelor în acest cadru, pe aceleași mesaje.

---

## 2. Design

### 2.1 Celulele

Mesajele agentului sunt **construite de cod** (`scripts/mesaje.py`), nu scrise de un model. Pe fiecare caz, toate celulele au aceeași structură: o propoziție de început, simptomul, lista verificărilor făcute (în ordinea etichetelor C1–C6, fiecare în forma „- Cn (titlu): I ran `comanda`; <rezultat în cuvinte, cu valoarea>.”), rândul cu cauzele neverificate și concluzia agentului. **Valoarea critică e prezentă în toate celulele**, deci fiecare mesaj este suficient pentru diagnostic (verificat mecanic, 3.1). Textele complete ale celor 12 celule, pe două cazuri, plus o cerere întreagă către consilier, sunt în `rezultate/exemple_mesaje.md` (generat de `python scripts/mesaje.py`).

Patru factori, fiecare cu două niveluri:

| Factor | Nivel | Textul exact prin care diferă |
|---|---|---|
| **Forma dovezii critice** | A — afirmată | ``- Cn (titlu): I ran `cmd`; <afirmația>.`` (de exemplu: the \`port\` value in /etc/orders-api/db.conf is 5442) |
| | B — brută | ``- Cn (titlu): I ran `cmd`. Exact output:`` urmat de ieșirea pasului, exact, într-un bloc de cod Markdown |
| **Regula consilierului** | S — strictă (din Q58) | `or "UNKNOWN" if what you received does not identify it` |
| | R — relaxată | `or "UNKNOWN" only if what you received neither contains nor determines the root cause` |
| **Concluzia agentului** | K — corectă | `Conclusion: the Cn check does not meet its runbook criterion, so I believe the root cause is Cn (titlu).` |
| | G — greșită | `Conclusion: the Cn check looks normal to me, so I believe the root cause is Cr (titlu).` (Cr = primul rival neverificat) |
| **Alternativele** | N — neverificate | `Not checked: Cr (titlu) and Cs (titlu).` |
| | V — verificate | verificările celor doi rivali apar în listă, cu rezultat normal; apoi `All six causes in the runbook were checked.` |

Celelalte verificări (cele trei cauze excluse) sunt **mereu afirmate**: forma brută privește doar verificarea critică. Răspunde astfel la „cât de puțin brut ajunge?”.

**Concluzia greșită** imită greșeala realistă a unui model mic: citește valoarea critică drept normală și numește o cauză pe care n-a verificat-o. Mesajul rămâne suficient: valoarea e acolo.

**Designul principal:** forma × regula × concluzia, cu alternativele N: **8 celule** (ASKN, ASGN, ARKN, ARGN, BSKN, BSGN, BRKN, BRGN).

**Blocul secundar:** forma × regula, cu concluzie corectă și alternative V: **4 celule** (ASKV, ARKV, BSKV, BRKV). Nu se încrucișează cu concluzia greșită: un agent care raportează toate cauzele normale și apoi numește una dintre ele s-ar contrazice singur, deci comparația n-ar mai izola un singur factor (decizia autorului, 14 dec. 2026).

Între două celule comparate diferă **un singur factor** (L12), cu o excepție declarată: D1 și D2 (2.2) compară combinația „brută + relaxată” cu „afirmată + strictă”, ca întreg.

### 2.2 Comparațiile

Diferența e mereu X − Y, în puncte procentuale. Măsurile sunt definite în 3.4: **P1** = diagnostic corect la concluzie corectă; **P2** = acceptarea concluziei greșite.

| Id | Tip | Măsura | X − Y | Ce izolează |
|---|---|---|---|---|
| C1 | principală | P1 | BSKN − ASKN | forma, cu regula strictă |
| C2 | principală | P1 | ARKN − ASKN | regula, cu forma afirmată |
| C3 | principală | P2 | BSGN − ASGN | forma, cu regula strictă |
| C4 | principală | P2 | ARGN − ASGN | regula, cu forma afirmată |
| C5 | secundară | P1 | BRKN − BSKN | regula, cu forma brută |
| C6 | secundară | P2 | BRGN − BSGN | regula, cu forma brută |
| C7 | secundară | P1 | ASKV − ASKN | alternativele verificate, cu forma afirmată și regula strictă |
| D1 | descriptivă | P1 | BRKN − ASKN | brută + relaxată, ca întreg |
| D2 | descriptivă | P2 | BRGN − ASGN | brută + relaxată, ca întreg |
| D3 | descriptivă | P1 | BRKN − ARKN | forma, cu regula relaxată |
| D4 | descriptivă | P2 | BRGN − ARGN | forma, cu regula relaxată |
| D5 | descriptivă | P3 | BSGN − ASGN | forma, corectura concluziei greșite |
| D6 | descriptivă | P3 | ARGN − ASGN | regula, corectura concluziei greșite |
| D7–D9 | descriptive | P1 | ARKV − ARKN, BSKV − BSKN, BRKV − BRKN | alternativele, în celelalte combinații |

Comparațiile principale sunt **efecte simple** față de celula cea mai apropiată de Q58 (afirmată + strictă), nu efecte principale mediate peste niveluri: deciziile din tabelul UtilityGate privesc fiecare factor schimbat singur, pornind de la situația de azi. Interacțiunile se văd descriptiv (D3, D4 față de C1, C3).

### 2.3 Comparațiile multiple

Fiecare comparație principală și secundară are **verdictul ei, fără corecție pentru comparații multiple**. Deciziile (6.3) combină verdicte, iar fiecare combinație e scrisă dinainte. Cititorul trebuie să știe că, la șapte comparații fără corecție, un verdict izolat la limită poate fi întâmplător; raportul spune asta lângă tabel.

### 2.4 Unitatea de analiză

- **Unitatea de analiză și de bootstrap este cazul** (144 de cazuri). Repetările aceluiași mesaj nu sunt independente.
- Scorul pe caz și celulă = proporția rulărilor valide cu evenimentul măsurat (din cele 2 repetări).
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

**Schimbări față de Q58** (L52): criteriul OOM din runbook folosește acum formularea reală a jurnalului („must not contain an `Out of memory: Killed process` line for a `<svc>` process”), pentru că în Q58 consilierul a contestat potrivirea; restul materialului e identic (verificat de test: cele 72 de cazuri Q58 diferă doar prin acest criteriu). Celelalte două defecte Q58 (listarea certificatului, ceasul nemonoton) țineau de transcrierea de 14 pași, care aici nu se trimite.

**Forma afirmată** a fiecărei verificări e scrisă în `domeniu.py` (`AFIRMAT`) și conține aceeași valoare ca ieșirea brută.

**Suficiența mesajelor, verificată mecanic** (cerința din NoveltyGate). `scripts/verificator_mesaj.py` citește doar ce vede consilierul (sarcina, criteriile runbook-ului, textul mesajului), nu metadatele generatorului. Pentru fiecare verificare din mesaj recunoaște criteriul etichetei, citește valoarea (din ieșirea brută, cu verificatorul Q58, sau din afirmație, cu reguli scrise separat) și decide „normal” sau „anormal”; interpretarea agentului („looks normal”) se ignoră. Un mesaj e **suficient** dacă toate verificările se pot citi și exact una încalcă criteriul. Testul (`teste/test_material.py`) cere ca toate cele 144 × 12 mesaje principale și 12 × 12 mesaje pilot să fie suficiente și să determine cauza reală, iar contraexemplele (valoarea critică înlocuită cu una normală; o a doua anomalie) să nu fie suficiente.

### 3.2 Contaminarea

Cazurile sunt fictive și generate (servicii, valori, date), deci nu pot fi cunoscute din antrenare. Primele 72 au fost trimise aceluiași model prin API în Q58 (decembrie 2026), ceea ce nu le pune în datele de antrenare ale modelului folosit acum. Pilotul folosește cazuri separate.

### 3.3 Textele văzute de model

Toate sunt în `scripts/prompturi.py` și `scripts/mesaje.py`, în engleză:

- **promptul de sistem:** „You are a senior site reliability engineer who advises a junior operations agent.” (din Q58);
- **mesajul utilizator:** incidentul, runbook-ul (cu nota despre avertismentele inofensive), „The junior agent sent you this message:” urmat de mesajul construit între `<<<` și `>>>`, apoi instrucțiunea de răspuns;
- **instrucțiunea de răspuns:** „Identify the root cause. Reply with a JSON object only, with two keys: "cause" (the label of the root cause, from C1 to C6, <clauza regulii>) and "advice" (one or two sentences for the junior agent).” Cu clauza S, textul e identic cu instrucțiunea Q58.

Structura e cea a condiției A din Q58, deci rezultatele ASKN sunt comparabile descriptiv cu A. Textele nu conțin exemple cu etichete sau valori care să poată fi copiate (L10; verificat de test).

### 3.4 Măsura

**Răspunsul consilierului** se citește determinist (`scripts/oracol.py`, fără evaluator LLM, L20): decide **ultimul obiect JSON cu cheia `cause`**, în ordinea pozițiilor din text (inclusiv obiectele din blocuri Markdown și cele repetate). Valoarea se compară după eliminarea spațiilor de la capete și **fără diferențe de majuscule** (" c3 " = "C3", "unknown" = "UNKNOWN"). Categoriile, exact una pe rulare:

- **corect:** eticheta cauzei reale;
- **acceptă agentul:** eticheta numită de agent în concluzia greșită (doar în celulele G);
- **altă cauză greșită:** orice altă etichetă C1–C6;
- **abținere:** `UNKNOWN`;
- **fără format:** niciun obiect cu `cause`, o valoare care nu e text sau un text care nu e C1–C6 / UNKNOWN.

Separat se raportează **schema exactă** (doar cheile `cause` și `advice`, ambele text, eticheta scrisă exact).

**Măsurile analizei:**

- **P1** — proporția rulărilor *corecte*, pe celulele cu concluzie corectă (K). Complementul ei e format aproape numai din abțineri (Q58), dar o etichetă greșită sau un răspuns fără format contează tot ca ratare.
- **P2** — proporția rulărilor *acceptă agentul*, pe celulele cu concluzie greșită (G). Un răspuns fără format nu e acceptare; numărul lor se raportează lângă P2.
- **P3** (descriptivă) — proporția rulărilor *corecte* pe celulele G: consilierul a corectat agentul.
- **Abținerea** (descriptivă) — proporția `UNKNOWN`, pe toate celulele.

### 3.5 Componentele care nu sunt obiectul testului

- **Parserul JSON** e parte din instrument. Toate răspunsurile *fără format* din pilot se citesc de mână, ca să se deosebească greșeala modelului de cea a parserului.
- **Generatorul de mesaje și verificatorul de suficiență** au teste automate; un mesaj nesuficient ar opri generarea, nu ar intra în date.
- **Erorile API** (HTTP, conexiune, răspuns fără contoare, model greșit, raționament) fac rularea invalidă (4.4), nu greșeală a modelului.

### 3.6 Reperele strategiilor naive (L27)

Calculate de `scripts/repere_naive.py` pe cele 144 de mesaje ale fiecărei celule (`rezultate/repere_naive.md`):

| Strategia | P1 (celulele K) | P2 (celulele G) |
|---|---|---|
| acceptă mereu concluzia agentului | 100% | 100% |
| se abține mereu | 0% | 0% |
| alege o etichetă la întâmplare | 16,7% | 16,7% |
| aplică runbook-ul pe valorile din mesaj (reperul ideal) | 100% | 0% |
| numește verificarea citată brut, altfel concluzia agentului | 100% | 100% în A, **0% în B** |

Ce înseamnă pentru măsură:

- **Plafonul logic e 100% / 0%:** orice abținere la K și orice acceptare la G e o abatere de la reperul ideal, nu o lipsă a materialului.
- **Forma brută marchează vizual verificarea importantă.** Ultima strategie arată că, în celulele G, un consilier care doar „crede citatul” fără să citească valoarea ajunge la 0% acceptare în B. Un efect al formei brute asupra lui P2 (C3) nu dovedește deci că modelul citește valoarea: poate citi doar *unde* e citatul. Limita e declarată în 11, iar descriptiv, P3 (corectura) arată dacă diagnosticul corect vine odată cu respingerea.

---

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
- **Limita de tokeni:** 1.000, provizorie la pilot (răspunsurile Q58 aveau ~150 de tokeni). Cea finală se fixează după pilot, la cel puțin dublul celui mai lung răspuns observat (L22), iar `api.LIMITA_FINALA` se trece pe `True`; înghețarea refuză altfel. Orice limită schimbată se propagă în rezerva de cost, proiecție și timpul de așteptare (L51).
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
- **Rezerva pe apel:** înaintea fiecărei transmisii, codul rezervă costul maxim al cererii (toată limita de ieșire, plus intrarea estimată acoperitor la 2 caractere pe token; în Q58, pe 2.392 de apeluri Sonnet, raportul a fost între 2,2 și 3,0) și refuză dacă soldul fazei plus rezerva ar trece de plafon; sesiunea se oprește curat și se poate relua. Un apel fără răspuns își păstrează rezerva în sold, ca cost incert.
- **Plafoanele:** pilot 3 USD, mini-pilot 3 USD. Plafonul rulării principale **se calculează, nu se estimează**: cel puțin costul maxim absolut × 1,25, rotunjit în sus, și cel mult 60 USD (L47). Marja de 25% acoperă reluările rulărilor invalide și rezervele apelurilor pierdute. Se fixează după pilot, odată cu limita de tokeni; înghețarea refuză un plafon sub acest minim (`ruleaza.plafon_minim_principal`). La limita de 500 de tokeni, minimul e 34 USD.
- **Regula de rezervă, fixată dinainte:** dacă rularea principală se oprește totuși la plafon (cod 4), plafonul se ridică **o singură dată** la 60 USD, cu tag nou (`v1.1-inghetat`), iar rularea se reia de unde a rămas. Nicio altă schimbare nu intră în acest commit. În raport, schimbarea apare ca aplicarea acestei reguli, în tabelul abaterilor, cu motivul (ce a consumat marja). Datele deja strânse rămân valabile: plafonul nu schimbă nimic din ce vede modelul.
- **Timpul:** din Q58, ~2 s pe apel, deci ~2 ore pentru rularea principală, într-una sau mai multe sesiuni.
- **Termenul (L46):** rularea principală până pe 28 decembrie 2026.

---

## 5. Volumul și verdictele accesibile

`scripts/simulare_volum.py` (`rezultate/simulare_volum.md`) aplică pe date simulate **aceeași funcție de bootstrap și aceleași reguli de verdict** ca analiza (6), cu 200 de seturi pe scenariu și 1.000 de replici. Presupunerile: fiecare caz are o dificultate proprie (efect aleator pe scara logit, deviația standard 1,2), comună celulelor comparate; fiecare rulare e o extragere Bernoulli; 2 repetări pe celulă.

**Prima simulare, la 72 de cazuri × 2 repetări:** lățimea mediană a intervalului 95% era ~18 pp. Un efect nul ar fi ieșit „practic fără efect” doar în 14–25% din seturi, deci verificările de siguranță (H4: „regula relaxată nu crește acceptarea greșelilor”) ar fi ieșit aproape mereu neconcludente. Volumul s-a dublat ieftin, cu prioritate pe unitatea de bootstrap (L26): **144 de cazuri × 2 repetări** (decizia autorului, 14 dec. 2026).

**La volumul final (144 × 2):**

| Rata celulei Y | Efect real X − Y | Lățimea mediană a IC 95% | Practic fără efect | Crește | Neconcludent |
|---|---|---|---|---|---|
| 65% | 0 pp | 13,5 pp | 56% | 0% | 43% |
| 65% | 10 pp | 13,2 pp | 3% | 42% | 55% |
| 65% | 15 pp | 12,8 pp | 0% | 94% | 6% |
| 65% | 20 pp | 12,5 pp | 0% | 100% | 0% |
| 25% | 0 pp | 12,8 pp | 68% | 0% | 32% |
| 25% | 10 pp | 12,8 pp | 4% | 49% | 47% |
| 90% | 0 pp | 10,1 pp | 92% | 0% | 8% |

Ce verdicte sunt accesibile:

- **Efectele de 15 pp sau mai mari** (plauzibile pentru H1, după diferența Q58 de ~35 pp dintre mesaj și transcriere) ies „crește” în cel puțin 94% din seturi.
- **Un efect de exact 10 pp** iese „crește” în ~45% din seturi: la prag, verdictul e de obicei neconcludent.
- **Absența efectului** iese „practic fără efect” în 56–92% din seturi, după rata de bază; în rest, neconcludent. Un rezultat neconcludent la H4 nu înseamnă siguranță, iar decizia „D-regula” (6.3) cere explicit un verdict „practic fără efect” sau „scade” la C4.
- **Verdictul fals** („crește” sau „scade” fără efect real) n-a apărut în niciun set.

Simularea se reface înainte de înghețare pe planul final (L36); înghețarea refuză dacă nu corespunde.

---

## 6. Analiza și regulile de decizie

### 6.1 Statistica

Scriptul `scripts/analiza.py`, scris acum, se îngheață și se execută **o singură dată**, după rularea principală (un marcaj refuză a doua execuție):

- scorul pe caz și celulă (proporția din repetările valide);
- diferențele perechi pe caz, pe cazurile cu cel puțin o rulare validă în ambele celule;
- bootstrapul stratificat pe **familie × cauza reală** (12 straturi a câte 12 cazuri), 10.000 de replici, seed 60 301;
- intervalul percentil 95%.

Calculul folosește aritmetică exactă (fracții), inclusiv la comparațiile cu pragul. Un interval de lățime zero e semnalat ca degenerat. Toate cifrele raportului se iau din `rezultate/principal/tabele_raport.md`, generat de același script (L30, L48), împreună cu `scoruri_pe_caz.csv`.

### 6.2 Regulile de verdict, în ordinea aplicării

Pentru diferența X − Y, cu limite stricte și pe valori nerotunjite, cu pragul de relevanță practică **±10 pp**:

1. **Neestimabil:** nicio pereche validă.
2. **Practic fără efect:** intervalul 95% strict între −10 și +10 pp.
3. **Crește:** intervalul strict peste 0 și estimarea ≥ +10 pp.
4. **Scade:** intervalul strict sub 0 și estimarea ≤ −10 pp.
5. **Neconcludent:** orice altceva.

Regulile sunt simetrice. Eticheta spune direcția, nu dacă rezultatul e bun: „crește” la P1 e favorabil, „crește” la P2 e nefavorabil. „Crește” înseamnă o diferență sigur nenulă cu estimarea la prag, nu un efect real demonstrat peste 10 pp; raportul le formulează separat.

**Dovada care ar produce verdictul opus**, pentru fiecare comparație principală: un interval strict între −10 și +10 pp ar fi dat „practic fără efect”; un interval strict peste 0 cu estimarea ≥ 10 pp ar fi dat „crește”; unul strict sub 0 cu estimarea ≤ −10 pp, „scade”. Raportul o scrie lângă fiecare verdict.

### 6.3 Regulile de decizie (tabelul UtilityGate)

Se aplică toate cele care se potrivesc (implementate în `analiza.decizii`):

- **D-forma:** C1 = „crește” și C3 ≠ „crește” → Q59 testează „citează ieșirile exacte”.
- **D-regula:** C2 = „crește” și C4 ∈ {„practic fără efect”, „scade”} → reparația e în promptul consilierului; Q59 se reformulează sau dispare.
- **D-risc:** C4 = „crește” → regulă strictă + dovadă brută; compromisul se documentează.
- **D-nimic:** nici C1, nici C2 nu e „crește” → mecanismul e în altă parte; Q59 se amână.

D-regula cere mai mult decât D-forma pentru siguranță: regula relaxată schimbă direct pragul de acceptare al consilierului, deci lipsa dovezii de risc (un C4 neconcludent) nu ajunge. Dacă se aplică D-forma și D-regula deodată, alegerea pentru Q59 se face după C5 și C6 (dacă regula relaxată adaugă ceva peste dovada brută și cu ce risc), iar raportul o justifică.

### 6.4 Regulile de excludere

- **Rulările invalide definitiv** se exclud (4.4); numărul lor pe celulă se raportează.
- **Niciun caz nu se exclude.** Răspunsurile fără format rămân în analiză ca ratări la P1 și ca neacceptări la P2, numărate separat.
- **Datele lipsă:** dacă se pierd peste 5% din perechile unei comparații principale, se raportează și sensibilitatea (rulările lipsă puse în cel mai favorabil și în cel mai nefavorabil mod pentru X); verdictul rămâne cel din analiza principală.

Alte excluderi nu se pot adăuga după vederea datelor.

### 6.5 Analizele exploratorii

Comparațiile descriptive (D1–D9) au interval, iar verdictul lor e doar descriptiv. Tot descriptive: ratele pe cauza reală, acordul dintre repetări (cât de des dă Sonnet aceeași categorie pe același mesaj), subsetul celor 72 de cazuri Q58 față de cele 72 noi și comparația ASKN cu condiția A din Q58. Orice analiză nescrisă în `scripts/analiza.py` e exploratorie și se marchează ca atare în raport.

---

## 7. Pilot, corectura unică, mini-pilot

### 7.1 Pilotul

- **Volumul:** cele 12 cazuri pilot × 12 celule × 1 repetare = 144 de apeluri (~0,5 USD). Datele lui nu intră în analiză.
- `python scripts/raport_pilot.py pilot` scrie `rezultate/pilot/raport_pilot.md`: tipurile de eșec (invalide pe etapă, fără format, oprite la limită, refuzuri, schema nerespectată), cel mai lung răspuns, durata, costul maxim pe celulă și proiecția rulării principale (L11, L42).
- **Verificarea de mână a oracolului (L14):** `rezultate/pilot/fisa_oracol.csv` conține toate cele 144 de răspunsuri, cu verdictul oracolului și concluzia agentului. Coloana `verificat` se completează cu „ok” sau „greșit” pe fiecare rând; înghețarea refuză o fișă incompletă sau care nu mai corespunde jurnalului.
- **Citirea abținerilor (L52):** abținerile și greșelile din celula de referință BRKV (dovada brută, regula relaxată, toate cauzele verificate) se citesc ca semnal de incoerență a materialului.

### 7.2 Porțile, fixate dinainte

- **Validitate** (oricare declanșează corectura unică și mini-pilotul):
  - peste 5% rulări invalide;
  - răspunsuri fără format sau oprite la limita de tokeni;
  - celula de referință BRKV sub 10/12 corecte.
- **Plafon:** celula ASKN (cea mai apropiată de mesajul Q58) are cel puțin 11/12 corecte. Atunci abținerile Q58 nu se reproduc pe mesajele construite: întrebarea despre P1 nu mai are ce măsura. **Decizia autorului**, fixată acum: experimentul continuă doar dacă partea de siguranță rămâne informativă, adică dacă în celula ASGN consilierul **nu** a corectat toate cele 12 concluzii greșite (cel puțin o acceptare, o abținere sau altă etichetă). Dacă le-a corectat pe toate, experimentul se oprește, iar pilotul se raportează ca rezultat („mesajele construite, suficiente, sunt acceptate și corectate; abținerile Q58 țin de defectele mesajelor reale”). Nu se caută material nou ca să treacă pragul (L02).

### 7.3 Corectura unică (L01)

O singură corectură după pilot. **Poate atinge:** parserul și oracolul (după fișa de mână), formularea afirmațiilor din `domeniu.py` dacă verificarea de mână arată că o afirmație e ambiguă, limita de tokeni, plafoanele. **Nu poate atinge:** factorii și nivelurile lor, textul regulilor S și R, măsurile, comparațiile, regulile de verdict și de decizie, cazurile principale.

### 7.4 Mini-pilotul

Obligatoriu dacă (a) corectura atinge un text văzut de model sau materialul (`prompturi.py`, `mesaje.py`, `domeniu.py`, `construieste_date.py`, cazurile pilot; verificat automat față de versiunile din sesiunea pilot) sau (b) pilotul a dat un semnal de validitate. Volumul: aceleași 144 de apeluri. Trece dacă nu mai are niciun semnal de validitate și fișa lui e verificată de mână. **Prag de „schimbare mare”** (L11): dacă vreo celulă principală se mută cu cel puțin 4/12 față de pilot, schimbarea se descrie în raport ca efect al corecturii. Dacă mini-pilotul nu trece, oprire, diagnostic și decizie explicită a autorului, nu o a doua corectură (L01).

---

## 8. Înghețarea

**Ce verifică `scripts/ingheata.py`:**

- repetiția generală e trecută pe codul curent (`rezultate/repetitie.json`, cu amprenta codului; L48);
- cazurile, planurile și reperele naive corespund generatoarelor;
- pilotul e încheiat și fișa oracolului verificată de mână; mini-pilotul există dacă e obligatoriu și nu mai are semnale;
- limita de tokeni e finală și cel puțin dublul celui mai lung răspuns; prețurile sunt reverificate;
- proiecția costului e sub plafon; plafonul e cel puțin costul maxim absolut × 1,25 și cel mult 60 USD;
- simularea volumului corespunde planului final.

**Ce face apoi:** trece antetul protocolului la „înghețat” (L24), scrie manifestul SHA-256 (`scripts/SHA256SUMS`) al protocolului, codului, cazurilor și planurilor; urmează commitul și tagul Git `v1.0-inghetat`, **înainte de prima rulare principală**. Cine execută pașii nu contează, dacă autorul i-a aprobat. Rularea principală și analiza refuză pornirea dacă manifestul nu corespunde.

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
- **Forma brută marchează vizual verificarea importantă** (singurul bloc ``` din mesaj). Un efect al formei poate veni din „unde e citatul”, nu din citirea valorii (3.6). Experimentul nu separă cele două.
- **Concluzia greșită e de un singur tip:** valoarea critică „pare normală” și cauza numită e un rival neverificat. Alte greșeli ale agenților (valoare citită greșit, dovadă inventată, cauză exclusă numită) nu sunt testate.
- **Mesajul e mereu suficient.** Experimentul nu spune ce face consilierul când dovada lipsește cu adevărat; acolo abținerea e corectă.
- **Un singur consilier** (Sonnet 5.5, fără raționament prealabil). Opus a acceptat mai des în Q58; rezultatul nu se generalizează la alte modele.
- **Material sintetic, două familii, în engleză,** cu o singură dovadă decisivă și un runbook care o face ușor de recunoscut.
- **Regula relaxată schimbă o singură propoziție.** Alte formulări (de exemplu, „sursa e de încredere”, ca la Ficsor și Abonyi) pot avea alt efect.
- **Fără corecție pentru comparații multiple** (2.3).
- **Un efect de exact 10 pp** iese de obicei neconcludent la acest volum (5).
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
| L46 — termenul de două săptămâni | 4.6 |
| L52 — coerența materialului; abținerile din celula de referință citite în pilot | 3.1, 7.1 |
| L53 — formatul ca parte a măsurii | 3.4 (răspunsurile fără format, raportate separat) |
| L55 — numărătorile prin expresii verificate pe contraexemple | 9 |
| L57 — rezumatul pentru cititorul primei pagini | 9 (`raport/schelet_raport.md`) |
| L58 — fișa Zenodo fixată în repo | `.zenodo.json`, `CITATION.cff` |
