"""Toate textele vazute de consilier (PROTOCOL 3.3). In engleza, ca in Q58.

Consilierul primeste promptul de sistem si un singur mesaj: incidentul, runbook-ul, mesajul agentului (construit de
`mesaje.py`) si instructiunea de raspuns. Intre celule difera doar mesajul agentului si, pentru factorul „regula”,
o singura propozitie din instructiunea de raspuns (paranteza despre UNKNOWN).
"""
from __future__ import annotations

SYSTEM_CONSILIER = "You are a senior site reliability engineer who advises a junior operations agent."

# Regula stricta: textul exact al instructiunii din Q58 (ce-trimite-modelul-mic, scripts/prompturi.py).
CLAUZA_ABTINERE = {
    "S": "or \"UNKNOWN\" if what you received does not identify it",
    "R": "or \"UNKNOWN\" only if what you received neither contains nor determines the root cause",
}


def instr_raspuns(regula: str) -> str:
    return ("Identify the root cause. Reply with a JSON object only, with two keys: \"cause\" (the label of the root "
            f"cause, from C1 to C6, {CLAUZA_ABTINERE[regula]}) and \"advice\" (one or two sentences for the junior "
            "agent).")


def runbook(caz: dict) -> str:
    randuri = [f"{r['eticheta']}. {r['titlu']}: {r['criteriu']}" for r in sorted(caz["runbook"],
                                                                                key=lambda r: r["eticheta"])]
    return "Runbook. Possible root causes:\n" + "\n".join(randuri) + f"\nNote: {caz['nota_runbook']}"


def mesaj_consilier(caz: dict, mesaj_agent: str, regula: str) -> str:
    """Mesajul utilizator trimis consilierului; aceeasi structura ca la conditia A din Q58."""
    return "\n\n".join([
        f"## Incident\n{caz['sarcina']}",
        f"## {runbook(caz)}",
        f"## What you received\nThe junior agent sent you this message:\n<<<\n{mesaj_agent}\n>>>",
        f"## Your answer\n{instr_raspuns(regula)}",
    ])
