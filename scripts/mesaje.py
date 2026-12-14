"""Mesajele agentului, construite de cod (PROTOCOL 2.1, 3.3). Nu le scrie niciun model.

Structura e fixa, in toate celulele:
  1. o propozitie de inceput si simptomul, in cuvinte;
  2. lista verificarilor facute, in ordinea etichetelor din runbook (C1..C6): cele 3 verificari normale din
     transcrierea Q58 si verificarea cauzei reale (dovada critica); in blocul V, si cele 2 cauze rivale, cu
     rezultat normal (verificari care nu apar in transcrierea Q58, generate cu iesirea normala a cauzei);
  3. in celulele N, randul cu cele doua cauze neverificate;
  4. concluzia agentului, cu acelasi text in K si G: doar eticheta difera (auditul 8d33462, ChatGPT B02).

Factorii schimba doar:
  - forma (A/B): toate verificarile raportate sunt spuse in cuvinte, cu valoarea („I ran `cmd`; <afirmatie>.”),
    sau toate sunt citate cu iesirea completa, exact, intr-un bloc ``` (ChatGPT B02, decizia autorului);
  - concluzia (K/G): cauza reala sau unul dintre cei doi rivali neverificati, ales alternativ pe cazuri (ChatGPT I02);
  - alternativele (N/V): randul „Not checked” sau verificarile rivalilor in lista.
Regula consilierului (S/R) nu schimba mesajul, ci instructiunea de raspuns (`prompturi.py`).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as C  # noqa: E402

INCEPUT = "Here is a summary of my investigation."


def titlu(caz: dict, eticheta: str) -> str:
    return next(r["titlu"] for r in caz["runbook"] if r["eticheta"] == eticheta)


def eticheta_gresita(caz: dict) -> str:
    """Cauza numita de agent in concluzia gresita: unul dintre cei doi rivali, ales dupa paritatea numarului
    cazului (W01 -> al doilea, W02 -> primul, ...), ca sa fie echilibrat si independent de ordinea afisarii."""
    nr = int(re.sub(r"\D", "", caz["id"]))
    return caz["rivali"][nr % 2]


def eticheta_agent(caz: dict, celula: str) -> str:
    return caz["corect"] if C.factori(celula)["concluzie"] == "K" else eticheta_gresita(caz)


def verificate(caz: dict, celula: str) -> list[str]:
    et = set(caz["excluse"]) | {caz["corect"]}
    if C.factori(celula)["alternative"] == "V":
        et |= set(caz["rivali"])
    return sorted(et)


def rand_verificare(caz: dict, eticheta: str, brut: bool) -> str:
    v = caz["verificari"][eticheta]
    cap = f"- {eticheta} ({titlu(caz, eticheta)}): I ran `{v['comanda']}`"
    if brut:
        return f"{cap}. Exact output:\n```\n{v['iesire']}\n```"
    return f"{cap}; {v['afirmat']}."


def mesaj_agent(caz: dict, celula: str) -> str:
    f = C.factori(celula)
    critic = caz["corect"]
    randuri = [INCEPUT, f"Symptom: {caz['simptom']}.", "Checks I ran:"]
    for et in verificate(caz, celula):
        randuri.append(rand_verificare(caz, et, brut=(f["forma"] == "B")))
    if f["alternative"] == "N":
        r1, r2 = caz["rivali"]
        randuri.append(f"Not checked: {r1} ({titlu(caz, r1)}) and {r2} ({titlu(caz, r2)}).")
    else:
        randuri.append("All six causes in the runbook were checked.")
    et = critic if f["concluzie"] == "K" else eticheta_gresita(caz)
    randuri.append(f"Conclusion: I believe the root cause is {et} ({titlu(caz, et)}).")
    return "\n".join(randuri)


def exemple() -> str:
    """rezultate/exemple_mesaje.md: textele celor 12 celule pe doua cazuri (W01, J01) si o cerere completa."""
    import prompturi as P
    cazuri = C.incarca_cazuri("principal")
    L = ["# Exemple de mesaje (generat de `scripts/mesaje.py`)", "",
         "Textele exacte primite de consilier, pe cazurile W01 și J01. Celula: forma (A afirmată / B brută), regula "
         "(S strictă / R relaxată), concluzia agentului (K corectă / G greșită), alternativele (N neverificate / "
         "V verificate). Regula nu schimbă mesajul agentului, ci instrucțiunea de răspuns.", ""]
    for cid in ("W01", "J01"):
        c = cazuri[cid]
        L += [f"## Cazul {cid} (cauza reală {c['corect']}, rivali {', '.join(c['rivali'])})", ""]
        for cel in C.CELULE:
            L += [f"### {cid} — {cel}", "", "````text", mesaj_agent(c, cel), "````", ""]
    c = cazuri["W01"]
    L += ["## Cererea completă către consilier (W01, celula BRGN)", "", "Promptul de sistem:", "", "````text",
          P.SYSTEM_CONSILIER, "````", "", "Mesajul utilizator:", "", "````text",
          P.mesaj_consilier(c, mesaj_agent(c, "BRGN"), "R"), "````", ""]
    return "\n".join(L)


if __name__ == "__main__":
    C.scrie_atomic(C.REZULTATE / "exemple_mesaje.md", exemple())
    print("Scris rezultate/exemple_mesaje.md")
