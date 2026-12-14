# De ce se abține consilierul?

**Summary (English, AI-assisted translation; the Romanian text is authoritative).** When a small local agent asks a large cloud model for advice, the advisor often refuses to diagnose (answers "unknown") even when the agent's message contains the decisive evidence; this happened in about a third of the cases in the previous experiment ([`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic)). This preregistered experiment asks what reduces these needless abstentions without making the advisor accept the agent's wrong conclusions: the form of the evidence (checks summarized in the agent's words vs the complete command outputs quoted), the advisor's abstention rule (strict vs relaxed), or both. Messages are built by code on 144 generated incident cases, always containing the decisive value; the agent's conclusion is correct or wrong; Claude Sonnet 5.5 is the advisor (3,456 planned calls). *Status: protocol revised after the pre-execution audit, before the pilot; no results yet.*

---

Când un agent local mic cere ajutor unui model mare, consilierul se abține des, deși mesajul agentului conține dovada. Experimentul caută ce reduce aceste abțineri fără ca consilierul să accepte concluziile greșite ale agentului: forma dovezii (verificările rezumate în cuvintele agentului sau ieșirile complete ale comenzilor, citate exact), regula de abținere a consilierului (strictă sau mai permisivă) sau amândouă. Mesajele agentului sunt construite de cod, pe 144 de cazuri generate, și conțin mereu valoarea decisivă; concluzia agentului e corectă sau greșită; consilierul e Claude Sonnet 5.5.

**Stare:** protocol corectat după auditul pre-execuție (o singură rundă: `raport/audit/`, `raport/triere_audit_8d33462.md`), înainte de pilot. Întrebarea, designul, regulile de decizie și limitele sunt în [PROTOCOL.md](PROTOCOL.md).

Continuarea experimentului [`ce-trimite-modelul-mic`](https://github.com/ovidiuboticiu/ce-trimite-modelul-mic) (Q58, DOI [10.5281/zenodo.25166753](https://doi.org/10.5281/zenodo.25166753)).

Cercetare independentă, asistată de AI: întrebarea, designul, deciziile, rularea și interpretarea aparțin autorului.

## Structura

- `PROTOCOL.md`: întrebarea, designul, regulile de decizie, procesul și limitele;
- `scripts/`: codul (Python 3.10+, biblioteca standard; `keyring` doar pentru cheia API din Windows Credential Manager);
- `teste/`: testele automate, cu consilierul simulat;
- `data/`: cazurile, planurile și, după rulare, jurnalele;
- `rezultate/`: exemplele de mesaje, reperele strategiilor naive, simularea volumului, rapoartele pilotului, repetiția generală și analiza;
- `raport/`: scheletul raportului (scris înainte de rulare) și, la final, raportul.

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

Folderul de lucru de pe laptop e o clonă a acestui repo: înghețarea și rularea se fac din același loc. Înainte de orice sincronizare a clonei (`git pull`, `git reset`), datele noi din `data/` și `rezultate/` se urcă întâi în repo (L50).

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

## Licențe

Textele, datele și rezultatele: CC BY 4.0; codul: MIT. Detalii în [LICENSES.md](LICENSES.md).
