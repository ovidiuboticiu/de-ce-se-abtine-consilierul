# Scheletul raportului Q60 (scris înainte de rulare; L48)

Urmează `triere-cercetare/standarde/raport_model.md`. Cifrele se iau **doar** din `rezultate/principal/tabele_raport.md` (tabelele T1–T7), regenerat de `scripts/analiza.py` pe datele reale, și din `scoruri_pe_caz.csv`. Locurile marcate „[din audit]” se completează după trierea auditului, cu fiecare constatare importantă (L33). Contribuția proprie a experimentului se consemnează explicit (Discuție, 8.1).

## Rezumat (română, o singură pagină)

Scris pentru cititorul care citește doar prima pagină (L57): fără sigle de celule, metoda în două-trei propoziții, factorii numiți în cuvinte („dovada citată exact”, „regula de abținere mai permisivă”, „concluzia agentului greșită”). Rezultatele: C1–C4 din T4, în cuvinte. Concluzia începe cu ce face cititorul care construiește un agent local care cere ajutor unui model mare (ce pune în mesaj, ce regulă dă consilierului), restrâns la ce s-a testat. Limita principală (mesaje construite, un singur consilier).

## Abstract (engleză, o singură pagină)

Background, Question, Design, Results (T4), Conclusion, Keywords; aceleași reguli de claritate.

## 1. Introducere

Tiparul agent mic – consilier mare; ce a arătat Q58 (abțineri pe mesaje care conțineau dovada); de ce contează: abținerea inutilă costă, acceptarea unei concluzii greșite e mai gravă.

## 2. Întrebarea

Din PROTOCOL 1: întrebarea, ipotezele H1–H4, tabelul UtilityGate și ce știa autorul dinainte (ce e confirmatoriu).

## 3. Context și literatură

Ficsor și Abonyi (forma dovezii și regula de abținere, sursă de încredere); Ling și colab. (opțiunea UNKNOWN); TelemetrySuffBench (eliminarea alternativelor); Evidence-Contract Pilot; Bayes-Sufficient Compression. NoveltyGate și a doua opinie (`triere-cercetare/pregatire/Q60/`, `a_doua_opinie/Q60_*`), descrise ca atare: căutare țintită, nu revizuire sistematică (L19).

## 4. Metodă

- **4.1 Design:** cei patru factori, cele 12 celule (designul principal 8, blocul secundar 4), de ce blocul nu se încrucișează cu concluzia greșită; politicile BS, AR, BR față de AS; comparațiile C1–C7, S1–S6, A1–A3, I1–I2 și D1–D8; unitatea (cazul); corecturile de la audit (concluzia simetrică, toate verificările citate în B).
- **4.2 Material:** cele 144 de cazuri (72 din Q58 + 72 noi), schimbarea criteriului OOM, verificarea mecanică a suficienței; contaminarea.
- **4.3 Mesajele construite:** structura fixă; exemple din `rezultate/exemple_mesaje.md` (Anexa A).
- **4.4 Textele văzute de model:** promptul de sistem, instrucțiunea, cele două clauze ale regulii.
- **4.5 Măsuri și oracol:** P1, P2, P3, abținerea; categoriile oracolului; reperele naive (`rezultate/repere_naive.md`), inclusiv strategia „crede citatul”.
- **4.6 Modelul:** Sonnet 5.5, raționamentul, limita de tokeni, prețurile.
- **4.7 Analiza:** bootstrap stratificat pe caz (familie × cauză), pragul ±10 pp, regulile de verdict și de decizie.
- **4.8 Volumul:** `rezultate/simulare_volum.md`; dublarea volumului înainte de audit.

## 5. Desfășurare și integritate

- **5.1 Audit:** Codex (cod și execuție) și ChatGPT (design și măsură), același commit; constatările și deciziile din trierea auditului. [din audit]
- **5.2 Pilot și corectura:** `rezultate/pilot/raport_pilot.md`; porțile (validitate, plafon); fișa oracolului verificată de mână; corectura unică; mini-pilotul, dacă a rulat, cu schimbările mari față de pilot.
- **5.3 Înghețarea:** manifestul, tagul `v1.0-inghetat`, commitul.
- **5.4 Fluxul rulărilor:** planificate → valide → invalide → reluate → excluse (T1); sesiunile și durata.
- **5.5 Controlul analizei:** analiza rulată o singură dată (`analiza_incheiata.json`).
- **5.6 Validarea umană:** fișa de validare (`rezultate/principal/fisa_validare.csv`), acordul oracol–citire.
- **5.7 Abateri de la protocol:** tabel (abaterea, motivul, momentul, efectul).

## 6. Rezultate

- **6.1 Rezultatele pe celule:** T2 (numărători) și T3 (rate cu IC).
- **6.2 Beneficiul și acceptarea:** T4, rândurile C1–C6, cu verdictul și dovada care ar fi produs verdictul opus.
- **6.3 Siguranța:** T4, rândurile S1–S6 (limita de sus a IC față de δ = 10 pp); sensibilitatea la date lipsă (T4b).
- **6.4 Deciziile:** T5 (starea fiecărei politici, regulile din PROTOCOL 6.3 care se aplică) și alegerea pentru Q59; secundarele A1–A3, I1–I2, C7.
- **6.5 Analize descriptive:** T4, rândurile D1–D8; T6 (acordul dintre repetări); T7 (pe cauză); T8 (subsetul Q58 față de cazurile noi); citirea abținerilor (eșantion, L55).
- **6.6 Probleme de execuție:** răspunsuri fără format, oprite la limită, refuzuri, schema nerespectată, rulări invalide pe etapă (T1, T2); costul.

## 7. Comparația cu experimentele anterioare (exploratorie)

T9: ASKN față de condiția A din Q58 pe aceleași 72 de cazuri (același consilier, aceeași instrucțiune, mesaj construit față de mesaj scris de 4B; comparație necontrolată).

## 8. Discuție

- **8.1 Ce arată rezultatele** și contribuția proprie a experimentului.
- **8.2 Ce nu arată rezultatele.**
- **8.3 Explicații alternative:** [din audit]; forma B schimbă și cantitatea de informație; un singur tip de concluzie greșită; regula R schimbă constrângerea și semantica; material sintetic.
- **8.4 Relevanța practică.**
- **8.5 Ce ar fi schimbat concluzia:** pentru fiecare verdict din T4, dovada opusă.
- **8.6 Lecții de proces.**
- **8.7 Întrebări deschise** („netestată aici”), inclusiv Q59.

## 9. Limite

PROTOCOL 11, plus ce apare în pilot și în rulare. [din audit]

## 10. Transparență, reproducere și rolul instrumentelor AI

„Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.” Reproducerea analizei din datele brute (`python scripts/analiza.py --reproducere DOSAR_NOU`); replicarea cu modelul.

## 11. Concluzie

## Bibliografie

## Anexe

- **A.** Exemple de mesaje și cererea completă (`rezultate/exemple_mesaje.md`).
- **B.** Scorurile pe caz (`rezultate/principal/scoruri_pe_caz.csv`).
- **C.** Reperele naive și simularea volumului.

## Verificarea față de standardele de raportare
