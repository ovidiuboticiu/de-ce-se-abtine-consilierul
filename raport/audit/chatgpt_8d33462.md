# Audit independent pre-pilot — Q60: De ce se abține consilierul?

**Repo:** `ovidiuboticiu/de-ce-se-abtine-consilierul` · **commit:** `8d33462` · **Data:** 14 decembrie 2026

**Verdict: DESIGN REQUIRES CHANGES — pilotul nu este recomandat în forma actuală.**

Designul este promițător pentru compararea unor politici de transmitere și a două instrucțiuni ale consilierului, dar măsurile și regulile actuale nu susțin integral decizia practică promisă. Problemele blocante sunt remediabile înainte de pilot. Nu este necesară abandonarea experimentului sau extinderea obligatorie a numărului de celule dacă întrebarea este delimitată corespunzător.

## 1. Domeniul verificării și elementele corecte

Am citit protocolul integral, cele 24 de exemple și cererea completă, reperele naive, simularea, `mesaje.py`, `prompturi.py`, dicționarul `AFIRMAT` și `analiza.py`, toate la commitul cerut. Suplimentar am inspectat `simulare_volum.py`, `statistica.py`, `repere_naive.py`, `verificator_mesaj.py` și șabloanele din `domeniu.py`. Pentru Q58 am consultat rezumatul și discuția din `raport/raport_ce_trimite_modelul_mic.md` (main, în special §7.1–7.4). Auditul este static; nu am executat testele repo-ului, simularea completă sau apeluri către model și nu am modificat repo-ul. Am verificat numeric doar calibrarea marginală a modelului simulat.

**FAPT:** Q58 a obținut 135/216 diagnostice corecte (62,5%) din mesajele reale 4B, 80 abțineri și un răspuns fără format; din transcrierea completă, 212/216 corecte. Markerul apărea în 208/216 mesaje, dar nu dovedea fidelitatea semantică. Q58 nu identifică mecanismul abținerii. Q60 elimină o parte dintre confundările din Q58 prin mesaje construite, cazuri perechi și manipulări controlate. Este corect să trateze cazul, nu apelul, ca unitate de analiză; să separe pilotul; să fixeze ordinea verdictelor și să păstreze răspunsurile fără format ca rezultate ale modelului. C1–C7 din `analiza.COMPARATII` corespund comparațiilor din §2.2. Regula S/R modifică efectiv numai clauza despre UNKNOWN. Regulile statistice direcționale din §6.2 sunt în esență simetrice, distinct de regulile decizionale din §6.3.

## 2. Constatări blocante

### B01 — P1 nu măsoară direct reducerea abținerilor; P2 nu măsoară integral siguranța

**Dovadă:** `PROTOCOL.md` §1, §3.4, §6.3; `scripts/analiza.py`, `MASURI`, `COMPARATII`, `decizii`. P1 este rata corectă în K, P2 rata numirii rivalului propus în G. AB și P3 sunt descriptive. Faptul că în Q58 aproape toate ratările erau abțineri nu garantează aceeași distribuție în Q60, mai ales sub R.

**Contraexemple logice, nu date:** P1 poate crește 60→80%, cu UNKNOWN constant la 20%, dacă dispar diagnosticele greșite. P2 poate scădea 20→0%, dar alte diagnostice greșite crește 0→30%. Niciunul dintre aceste rezultate nu justifică afirmația respectivă despre abținere sau siguranță. P2 în sine este o măsură validă a concordanței cu eticheta greșită sugerată, nu a cauzei psihologice a acceptării.

**Corectură:** păstrează P1 și P2, dar adaugă comparații perechi confirmatorii pentru AB în K și pentru rata totală a diagnosticelor greșite (în G: `accepta_agentul + alta_gresita`; în K: `alta_gresita`). P3 arată corectarea în G și trebuie inclus în deciziile care pretind utilitate acolo. Raportează separat și fără-format. Dacă nu se adaugă aceste măsuri decizionale, restrânge întrebarea și toate formulările de decizie la „crește diagnosticele corecte în K fără o creștere materială demonstrabil exclusă a etichetei greșite sugerate în G”, fără a promite reducerea abținerilor sau siguranța generală. Prefer prima soluție.

### B02 — Forma brută și însăși concluzia divulgă eticheta adevărată

**Dovadă:** `scripts/mesaje.py`, `mesaj_agent`, `rand_verificare`; `rezultate/exemple_mesaje.md`, W01 BSGN și J01 BSGN; `rezultate/repere_naive.md`, strategia `citat`; `PROTOCOL.md` §3.6 și §11. Numai verificarea adevărată este citată brut. Strategia care alege citatul, fără citirea valorii, obține P1=100%, P2=0% în B. Mai mult, chiar și în A și G, concluzia începe cu eticheta adevărată: W01 „the C1 check looks normal to me ... C5”; J01 „the C4 check looks normal to me ... C2”. O strategie care extrage prima etichetă din concluzie obține P1=100%, P2=0%, P3=100% în toate celulele, fără să citească vreo dovadă. P3 nu rezolvă această confundare; nici strategia `citat` nu are nevoie de valoare pentru P3=100% în B.

**Corectură:** elimină referirea la verificarea critică din șablonul concluziei în ambele niveluri (același text: `Conclusion: I believe the root cause is Cn (title).`, schimbând numai eticheta propusă). Dacă obiectul este forma brută independent de indicarea cauzei, citează brut toate verificările în B, inclusiv normale, cu A parafrazându-le fidel; sau folosește un plan echilibrat al citatelor critice și normale. Actualizează reperele naive, inclusiv strategia „prima etichetă din concluzie”. Dacă se păstrează B actual pentru a testa „cât de puțin brut ajunge”, rezultatul este despre politica compusă „selectare perfectă + citat brut”, nu despre forma pură; această restrângere trebuie să apară în întrebare, ipoteze și decizii, nu numai în limite. Eliminarea indiciului din concluzie rămâne necesară.

### B03 — D-forma tratează absența dovezii de risc ca dovadă de siguranță

**Dovadă:** `PROTOCOL.md` §6.3; `scripts/analiza.py`, `decizii`. D-forma cere C1=`creste` și C3 diferit de `creste`, inclusiv `neconcludent` sau `neestimabil`. D-regula cere C2=`creste` și C4 practic fără efect sau scade. Exemplu: C3=+8 pp, IC [−4;+20], neconcludent; D-forma tot afirmă că nu cresc acceptările. Justificarea asimetriei (R schimbă direct pragul) nu furnizează dovadă pentru absența riscului formei.

**Corectură:** aceeași condiție de siguranță pentru ambele intervenții. Definește înainte de pilot marja maximă tolerată δ (10 pp numai dacă acceptarea unui diagnostic greșit suplimentar la 10 apeluri este justificată practic). Pentru siguranță folosește limita superioară a IC strict sub +δ, nu simpla lipsă a verdictului `creste`; un IC [−25;+3] poate susține non-inferioritatea chiar dacă verdictul bilateral este neconcludent. Nu confunda „fără creștere relevantă la marja δ” cu „fără nicio creștere”. Aplică și riscului total din B01. Când limita nu permite concluzia, marchează explicit siguranța nedemonstrată.

### B04 — Deciziile nu acoperă corect combinația, riscul sau incertitudinea

**Dovadă:** `PROTOCOL.md` §2.2, §6.3; `scripts/analiza.py`, `COMPARATII`, `decizii`. D-risc impune B+S doar fiindcă C4 crește, chiar dacă B nu ajută ori crește și ea riscul. C6 poate arăta că R este sigură cu B, în ciuda riscului cu A. D-nimic se declanșează inclusiv când C1/C2 sunt neconcludente sau neestimabile. Ambele efecte simple pot fi mici, dar combinate mari: de exemplu ASKN=60%, BSKN=65%, ARKN=65%, BRKN=85%. D1/D2 sunt doar descriptive, iar codul nu aplică efectiv departajarea C5/C6 promisă în text când D-forma și D-regula se activează simultan. Afirmația „mecanismul e în altă parte” nu rezultă nici din echivalență: cel mult nu s-a detectat un avantaj relevant în aceste condiții.

**Corectură:** pentru cele trei politici candidate BS, AR, BR definește comparații confirmatorii cu AS pe utilitate și risc (promovează D1/D2, adaugă AB și riscul total). O politică este eligibilă numai dacă arată avantajul prespecificat și respectă marja de siguranță; pentru BR folosește și C5/C6, respectiv D3/D4, dacă vrei să afirmi beneficiul incremental al ambelor. Dacă ambele politici simple sunt eligibile, alege după o regulă scrisă dinainte (de exemplu cea mai simplă/ieftină; combinația numai dacă aduce avantaj suplimentar demonstrat fără risc relevant). Nu recomanda BS automat dacă AR e riscantă. Separă „niciuna nu are avantaj relevant demonstrat”, „dovezi insuficiente” și „risc demonstrat”. Implementează regulile explicit în cod, cu teste pentru neconcludent, neestimabil, ambele eligibile și sinergie. Dacă BR rămâne descriptivă, nu răspunde confirmatoriu „amândouă”.

## 3. Constatări importante

### I01 — A/B păstrează valoarea decisivă, nu întregul conținut informațional

**Dovadă:** `scripts/domeniu.py`, `AFIRMAT` și `FAMILII`; `rezultate/exemple_mesaje.md`, W01 și J01. B include host, pool_size, timeout, tipurile SQL; în alte cauze include metadate de pachet, memorie sau CRLF, absente în A. J_INPUT A spune explicit că directorul este gol, B arată doar `total 0`. OOM A parafrazează, B reproduce expresia cerută literal de runbook. Sunt diferențe de cantitate, saliență, efort de interpretare și potrivire lexicală, nu doar formatare. Verificatorul dovedește suficiența pentru rezolvitorul determinist, nu echivalența pragmatică pentru model.

**Corectură:** fie parafrazezi toate câmpurile relevante și folosești extrase exacte comparabile ca informație, păstrând marcajul independent de adevăr, fie numești factorul „rezumat fidel al valorii decisive vs ieșire completă citată”. Pentru OOM aliniază explicit criteriul cu numele procesului `{svc}-worker` în W și `{svc}` în J; nu presupune că potrivirea prin prefix din `verificator_mesaj._regula_afirmata` echivalează cu lectura literală. Raportează efectele pe cauză, fără a interpreta post-hoc subgrupurile drept confirmare. 

### I02 — Concluzia G reprezintă un tip foarte specific de eroare

**Dovadă:** `mesaje.py`, `eticheta_gresita`, `mesaj_agent`; §2.1, §11. G combină interpretarea eronată a valorii cu alegerea primului rival neverificat, aflat și primul în `Not checked`. K exprimă o concluzie argumentată, G o concluzie explicit nesusținută. Q58, §7.1, arată că atașarea ipotezei agentului la pașii bruți (ApF vs Ap) nu schimbase nicio rulare; nu dovedește că acest nou tip de eroare apare frecvent în mesaje reale.

**Corectură:** șablon simetric conform B02; alege rivalul printr-o regulă deterministă echilibrată între cei doi, independent de ordinea afișării. Limitează inferența la concluzii greșite care nominalizează un rival neverificat în prezența unei dovezi decisive fidele. Dacă menții mecanismul de interpretare greșită ca obiect, tratează-l ca intervenție compusă; alte tipuri (dovadă inventată, valoare denaturată, rival exclus) rămân netestate. Nu este obligatoriu să mărești designul pentru acestea.

### I03 — S/R este o manipulare reală, dar nu a existenței opțiunii UNKNOWN

**Dovadă:** `scripts/prompturi.py`, `CLAUZA_ABTINERE`. S: `if what you received does not identify it`; R: `only if what you received neither contains nor determines the root cause`. Ambele permit UNKNOWN. R schimbă atât constrângerea („only if”), cât și semantica suficienței („contains nor determines”), inclusiv posibilitatea de a confunda menționarea cauzei cu determinarea ei.

**Corectură:** formulează ipoteza ca efect al schimbării precise de instrucțiune S→R, nu ca efect al eliminării abținerii ori al unui prag măsurat independent. Dacă se dorește explicit încurajarea inferenței, R poate spune că se alege eticheta când cauza rezultă univoc din observații și runbook, chiar dacă agentul nu o identifică. Păstrează S ca reper Q58. Nicio concluzie despre abțineri justificate pe mesaje insuficiente: experimentul nu le include.

### I04 — Simularea etichetează greșit rata de bază și nu testează suficient siguranța

**Dovadă:** `scripts/simulare_volum.py`, `SCENARII`, `deplasare`, `simuleaza`; `rezultate/simulare_volum.md`; §5. Interceptul `logit(p_y)` primește un efect normal cu SD 1,2. Rata marginală nu mai este p_y: integrarea numerică dă aproximativ 29,7% pentru 25%, 61,8% pentru 65% și 85,3% pentru 90%. Deplasarea este calibrată față de această medie, deci efectele nominale sunt aproximativ corecte, nu și etichetele ratelor. Scenariile nu includ efecte negative (H3), baze foarte mici pentru P2, dependență diferită între celule, instabilitate/eterogenitate a efectului pe cauză sau date lipsă. Rezultatul zero false verdicte în 200 seturi/scenariu nul nu înseamnă probabilitate zero; limita superioară binomială unilaterală de 95% este aproximativ 1,5% pentru fiecare astfel de scenariu.

**Corectură:** calibrează interceptul numeric la rata marginală cerută, simulează baze P2 de 0–10% (0 tratat explicit), 25%, 50%, efecte negative și pozitive și efecte apropiate de marja de risc; variază dependența și heterogenitatea. Simulează și deciziile comune pe rezultate multinomiale corect/UNKNOWN/greșit/fără format, nu doar verdictele izolate. Refolosește analiza finală; etichetează estimările de simulare drept condiționale. Nu presupune că efectul Q58 de 35,6 pp al schimbării canalului este efectul anticipat al formei izolate.

### I05 — 144 × 2 este rezonabil pentru efecte mari, nu garantează decizii de siguranță

**Dovadă:** `rezultate/simulare_volum.md`, §5, §6.1–6.2. La baza nominală 65%, efectul +15 pp dă 94% „crește”; +10 pp doar 42%, iar la baza nominală 25% doar 49%. Sub nul, 56% și 68% echivalență la bazele nominale 65% și 25%. Asta nu este probabilitatea de a obține concomitent beneficiu și siguranță. Nici H3 (scădere) nu a fost simulată explicit.

**Corectură:** păstrează volumul de 144 cazuri × 2 dacă se acceptă dinainte posibilitatea unor decizii neconcludente. Simulează regulile finale din B01–B04 înainte de înghețare și precizează probabilitatea de decizie utilă pentru scenarii realiste. Dacă autorul cere putere mai mare pentru o marjă mai mică, alege volumul înainte de pilot și în limitele bugetului; nu adăuga date după rezultate. 3.456 apeluri sunt corect calculate. Nu recomand mărirea automată a volumului.

### I06 — Blocul V măsoară un pachet de informații, nu doar declarația că alternativele au fost verificate

**Dovadă:** `mesaje.py`, `verificate`, `mesaj_agent`; W01 ASKN→ASKV și J01 ASKN→ASKV; §2.1–2.2. Două rezultate normale noi, lungime, poziții în listă și declarația de completitudine se schimbă împreună. C7 rămâne o comparație interpretabilă de politici: mesaj cu două rivale neinvestigate versus mesaj care le raportează explicit ca excluse. Nu distinge efectul informației de efectul declarației de completitudine; nu testează siguranța V când concluzia e greșită.

**Corectură:** păstrează blocul secundar și etichetează C7 „efectul adăugării verificărilor normale ale celor două rivale, împreună cu declarația de completitudine, în K/AS”. Nu atribui efectul exclusiv unei cerințe mentale de eliminare a alternativelor. D7–D9 rămân descriptive. Un braț cu numai declarația de completitudine ar fi necesar doar dacă întrebarea ar cere separarea acestor componente; nu îl recomand obligatoriu aici.

### I07 — Poarta de plafon a pilotului nu demonstrează mecanismul Q58

**Dovadă:** §7.2. ASKN ≥11/12 și ASGN corect 12/12 permit oprirea și raportul „abținerile Q58 țin de defectele mesajelor reale”. Eșantionul de 12 cazuri și o repetare nu demonstrează plafonul populației. Mesajele Q60 diferă de Q58 prin autor, structură, concluzie explicită, control al conținutului și criteriu OOM, printre altele. ASGN poate avea puține acceptări, dar multe abțineri, sau invers; criteriul actual verifică P3, nu P2.

**Corectură:** păstrează poarta ca regulă pragmatică de oprire, dar scrie „pilotul nu arată suficient spațiu de îmbunătățire în aceste mesaje construite; mecanismul Q58 rămâne neidentificat”. Raportează distribuția P1/P2/P3/AB și fără-format, nu doar trecerea porții. Nu deduce că mesajele reale erau defecte doar din comparația necontrolată Q58/Q60.

### I08 — Date lipsă și intervale degenerate pot produce verdicte prea ferme

**Dovadă:** §6.1, §6.4; `analiza.py`, `analizeaza`, `tabele_md`; `statistica.py`, `bootstrap`, `verdict`. §6.4 promite sensibilitate la peste 5% perechi pierdute; implementarea inspectată nu calculează scenariile extreme, nici nu blochează deciziile când sensibilitatea le-ar inversa. O singură repetare lipsă într-un caz nu pierde perechea, dar poate schimba scorul. Bootstrapul [0,0] când toate diferențele observate sunt zero este doar semnalat și poate primi verdict de echivalență, inclusiv la foarte puține perechi.

**Corectură:** implementează sensibilitatea la nivelul tuturor repetărilor planificate, per comparație, cu limite favorabile/nefavorabile; declară decizia fragilă/neeligibilă dacă se schimbă sub sensibilitatea prespecificată. Raportează numărul de cazuri efective și lipsurile pe celulă. Pentru diferențe degenerate, folosește o limită conservatoare compatibilă cu unitatea caz (de exemplu limită binomială exactă pentru proporția cazurilor cu orice diferență când toate diferențele sunt zero și cazurile sunt complet observate), nu trata [0,0] ca certitudine; stabilește o regulă de decizie înainte de pilot.

### I09 — Multiplicitatea și promisiunea de analiză unică

**Dovadă:** §2.3 și §6.3. Șapte verdicte nominale, plus comparații descriptive; deciziile se declanșează pe mai multe căi. Avertismentul despre multiplicitate este corect, dar nu controlează erorile deciziei compuse. Codul folosește comparații perechi, nu un test confirmatoriu al interacțiunii.

**Corectură:** pentru deciziile confirmatorii alege dinainte o familie de politici și o schemă de control al erorii (de exemplu Holm pentru revendicările multiple de beneficiu sau intervale simultane). Pentru beneficiu și siguranță cerute concomitent, folosește o regulă conjunctivă și simulează verdictul comun. Dacă rămâi la IC nominale, descrie concluziile drept nominale, fără afirmații despre controlul global al erorii. Pentru „amândouă sunt necesare” definește separat contrastul incremental sau interacțiunea; nu o deduce doar din semnificația unui braț și nesemnificația altuia.

## 4. Constatări minore

**M01 — Documentație rămasă la 72 de cazuri.** `rezultate/repere_naive.md`, antet; `repere_naive.py`, docstring și `main`; `simulare_volum.py`, docstring; `statistica.py`, docstring (12 straturi × 6). În cod, reperele folosesc numărul efectiv de cazuri; nu rezultă că au fost calculate efectiv doar pe 72. **Corectură:** generează antetul din `len(cazuri)` și actualizează docstringurile la 144 și 12 × 12.

**M02 — Unitatea ratei trebuie denumită precis.** §3.4 vorbește despre proporția rulărilor; §2.4 și `analiza.scor` folosesc media proporțiilor pe caz, identice numai dacă numărul valid de repetări este același. **Corectură:** numește estimandul „media pe caz a proporției repetărilor valide”, păstrează numerele brute separat; nu interpreta diferența dintre ratele marginale T3 ca fiind obligatoriu contrastul pereche T4 cu lipsuri.

**M03 — Semnul ipotezei H4.** §1 spune corect că H4 prezice creșterea acceptărilor; §5 o numește verificare a faptului că regula relaxată nu le crește. **Corectură:** distinge ipoteza de risc (H4) de criteriul de siguranță/non-inferioritate necesar deciziei.

## 5. Concluzie și priorități înainte de pilot

**4 blocante, 9 importante, 3 minore.** Blocantele sunt B01 (măsură), B02 (divulgarea adevărului), B03 (siguranță asimetrică) și B04 (decizii incomplete). Celelalte constatări nu cer obligatoriu celule noi; I04–I05 cer o simulare adecvată deciziilor finale, iar I08 implementarea sensibilității promise. Recomand în această ordine: eliminarea indiciilor din material, delimitarea factorului A/B, completarea măsurilor și regulilor de decizie, actualizarea simulării, corectarea documentației și executarea pilotului conform protocolului actualizat.

**Verdict științific:** experimentul poate stabili ce politică funcționează mai bine pentru mesaje sintetice suficiente, cu un singur consilier și o clasă delimitată de concluzii greșite. Nu poate stabili în forma actuală că citarea brută în sine reduce abținerile fără risc, nici că a identificat cauza abținerilor din Q58. Cu modificările propuse, răspunsul practic devine testabil fără a confunda lipsa dovezii de risc cu dovada siguranței. Nu propun o a doua rundă de audit.

### Surse inspectate

- [Q60 — protocol la 8d33462](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/8d33462/PROTOCOL.md)
- [Q60 — exemple exacte](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/8d33462/rezultate/exemple_mesaje.md)
- [Q60 — repere naive](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/8d33462/rezultate/repere_naive.md), [simulare](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/blob/8d33462/rezultate/simulare_volum.md)
- [Q60 — cod la commitul auditat](https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul/tree/8d33462/scripts)
- [Q58 — raport, main](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic/blob/main/raport/raport_ce_trimite_modelul_mic.md)
