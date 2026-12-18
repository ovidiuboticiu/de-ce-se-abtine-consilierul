# De ce se abține consilierul?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25324507.svg)](https://doi.org/10.5281/zenodo.25324507)

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** When a small local agent asks a large cloud model for help, the advisor often answers "unknown" even when the agent's message contains the decisive evidence (previous experiment, [`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic)). This preregistered experiment asks what reduces these abstentions without making the advisor accept the agent's wrong conclusions: quoting command outputs exactly instead of summarizing them, a more permissive abstention rule for the advisor, or both. Agent messages were built by code for 144 generated incidents; the advisor was Claude Sonnet 5.5 (3,456 valid runs). The protocol was preregistered, audited once by separate AI tools (not human peer review) and frozen with a Git tag and a SHA-256 manifest; pilot data were excluded.

- When the agent proposed the correct cause and left two causes unchecked, the advisor was right in 81.9% of runs. Exact quotes raised this to 94.1% (+12.2 pp, 95% CI 7.3 to 17.0), the permissive rule also to 94.1% (+12.2 pp, 8.3 to 16.3), and both to 98.6% (+16.7 pp, 12.5 to 21.2): preregistered verdict **increases** for all three. The gain came mostly from full-disk incidents.
- When the agent wrongly proposed a cause it had listed as unchecked, the advisor never accepted it (0 of 1,152 runs) and corrected it in 1,139; no variant produced wrong diagnoses (the preregistered 10 pp safety criterion was met, with degenerate intervals).
- The combination added only +4.5 pp over either change alone (**practically no effect**).

In a similar setup, either the permissive rule or exact quoting was enough. Limits: messages written by code; a single, structurally recognizable kind of wrong conclusion; some imperfect technical outputs in the generated material; one advisor, in English. Report: [`raport/raport_de_ce_se_abtine_consilierul.pdf`](raport/raport_de_ce_se_abtine_consilierul.pdf). Archived on Zenodo: [10.5281/zenodo.25324507](https://doi.org/10.5281/zenodo.25324507). *Status: completed.*

---

Când un agent local mic cere ajutor unui model mare, consilierul se abține des, deși mesajul agentului conține dovada. Experimentul caută ce reduce aceste abțineri fără să-l facă pe consilier să accepte concluziile greșite ale agentului: forma dovezii (verificările rezumate în cuvintele agentului sau ieșirile complete ale comenzilor, citate exact), regula de abținere a consilierului (strictă sau mai permisivă) sau amândouă. Mesajele agentului sunt construite de cod, pe 144 de cazuri generate, și conțin mereu valoarea decisivă; concluzia agentului e corectă sau greșită; consilierul e Claude Sonnet 5.5.

**Stare:** încheiat (16 dec. 2026). Raportul final, revizuit o singură dată după evaluarea independentă: [`raport/raport_de_ce_se_abtine_consilierul.pdf`](raport/raport_de_ce_se_abtine_consilierul.pdf) (sursa `.md` alături). Protocolul înghețat: [PROTOCOL.md](PROTOCOL.md), tag `v1.0-inghetat`.

Continuarea experimentului [`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic) (DOI [10.5281/zenodo.25166753](https://doi.org/10.5281/zenodo.25166753)).

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.

**Citare:** Boticiu, O. (2026). *De ce se abține consilierul?* (v1.0). Zenodo. https://doi.org/10.5281/zenodo.25324507 (vezi și `CITATION.cff`).

## Structura

- `PROTOCOL.md`: întrebarea, designul, regulile de decizie, procesul și limitele;
- `scripts/`: codul (Python 3.10+, biblioteca standard; `keyring` doar pentru cheia API din Windows Credential Manager);
- `teste/`: testele automate, cu consilierul simulat;
- `data/`: cazurile, planurile și, după rulare, jurnalele;
- `rezultate/`: exemplele de mesaje, reperele strategiilor naive, simularea volumului, rapoartele pilotului, rezultatul parcurgerii complete cu un consilier simulat (repetiția generală, făcută înainte de înghețare) și analiza;
- `raport/`: raportul final (PDF și sursa), scheletul scris înainte de rulare, auditul și trierea lui, evaluarea independentă și trierea ei, scripturile post-hoc (`calcule_raport.py`, `citire_abtineri.py`) și versiunea 1 a raportului, datată.

## Procesul

Ordinea etapelor e fixă:

1. protocol și cod;
2. auditul pre-execuție, într-o singură rundă: Codex verifică codul și execuția, ChatGPT designul și măsura, în paralel;
3. trierea constatărilor și corecturile aprobate, într-o singură rundă;
4. pilot;
5. o singură corectură (→ mini-pilot);
6. repetiția generală;
7. înghețare (tag `v1.0-inghetat`);
8. rularea principală;
9. analiza, rulată o singură dată;
10. citirea răspunsurilor;
11. raport;
12. evaluarea independentă a raportului;
13. o singură revizie;
14. publicare.

## Cum se rulează

Folderul de lucru de pe laptop e o clonă a acestui repo: înghețarea și rularea se fac din același loc. Înainte de orice sincronizare a clonei (`git pull`, `git reset`), datele noi din `data/` și `rezultate/` se urcă întâi în repo.

Cheia API Anthropic se citește din Windows Credential Manager (serviciul `ExploratorConexiuni`, aceeași cheie ca în experimentele anterioare) sau din variabila de mediu `ANTHROPIC_API_KEY`. Cheia nu se scrie în fișiere.

### Windows (PowerShell)

```powershell
cd D:\Users\User\Desktop\Experimente
git clone https://github.com/ovidiuboticiu/de-ce-se-abtine-consilierul De-Ce-Se-Abtine-Consilierul
cd De-Ce-Se-Abtine-Consilierul
python -m venv .venv
.venv\Scripts\python.exe -m pip install keyring
.venv\Scripts\python.exe -m unittest discover -s teste -v

# Pilotul (144 de apeluri, ~0,5 USD) și raportul lui:
.venv\Scripts\python.exe scripts\ruleaza.py pilot
.venv\Scripts\python.exe scripts\raport_pilot.py pilot
# rezultate\pilot\fisa_oracol.csv: coloana „verificat” se completează cu ok / gresit pe fiecare rând (PROTOCOL 7.1)

# După corectura unică (și mini-pilot, dacă e cazul: ruleaza.py minipilot, raport_pilot.py minipilot):
.venv\Scripts\python.exe scripts\simulare_volum.py
.venv\Scripts\python.exe scripts\repere_naive.py
.venv\Scripts\python.exe scripts\repetitie.py
.venv\Scripts\python.exe scripts\ingheata.py

# Rularea principală (3.456 de apeluri), apoi analiza, o singură dată, și fișa de validare:
.venv\Scripts\python.exe scripts\ruleaza.py principal
.venv\Scripts\python.exe scripts\analiza.py
.venv\Scripts\python.exe scripts\raport_pilot.py validare

# Verificarea analizei, într-un dosar nou (rezultatul oficial nu se suprascrie):
.venv\Scripts\python.exe scripts\analiza.py --reproducere rezultate\reproducere
```

Sesiunile se pot opri oricând (Ctrl+C) și se reiau cu aceeași comandă. Un clic în fereastra PowerShell poate pune rularea pe pauză (QuickEdit); se continuă cu o tastă.

### Linux și macOS

```bash
python3 -m venv .venv && .venv/bin/python -m pip install keyring
.venv/bin/python -m unittest discover -s teste -v
.venv/bin/python scripts/ruleaza.py pilot
# ... aceleași comenzi, cu căi scrise cu „/”
sha256sum -c scripts/SHA256SUMS      # după înghețare (pe macOS: shasum -a 256 -c scripts/SHA256SUMS)
```

## Reproducere și replicare

- **Reproducerea analizei:** intrările sunt jurnalul brut (`data/rulari_principal.jsonl`), planul (`data/plan_principal.json`), jurnalul sesiunilor (`data/sesiuni.jsonl`), registrul apelurilor API (`data/apeluri_api.jsonl`), cazurile și manifestul `scripts/SHA256SUMS`. Comanda `python scripts/analiza.py --reproducere DOSAR_NOU` reface tabelele și scorurile pe caz într-un dosar nou și le compară octet cu octet (SHA-256) cu rezultatul oficial. Fișierele text au finaluri de linie LF (`.gitattributes`), ca manifestul să fie valabil și pe Windows.
- **Replicarea:** rulările cu modelul sunt replicări, nu reproduceri: modelul prin API nu dă aceleași texte la a doua rulare. ID-ul modelului și prețurile, fixate în `scripts/comun.py` și `scripts/api.py`, se adaptează într-o copie.

## Notă despre etichetele interne

În protocol, în cod și în fișierele de audit apar etichete de lucru ale autorului: coduri formate din litera „Q” și două cifre (întrebările din lista lui de cercetare), din litera „L” și două cifre (lecții de proces din experimentele anterioare) și codurile constatărilor din audit (numele auditorului urmat de o literă și un număr). Experimentul anterior e [`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic). Protocolul și scripturile sunt înghețate cu amprente SHA-256, așa că etichetele au rămas în text. Ele nu sunt necesare pentru înțelegerea sau reproducerea experimentului: raportul final le explică în cuvinte acolo unde contează.

## Licențe

Textele, datele și rezultatele: CC BY 4.0; codul: MIT. Detalii în [LICENSES.md](LICENSES.md).
