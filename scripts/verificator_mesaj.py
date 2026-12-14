"""Verificatorul independent al mesajelor construite (PROTOCOL 3.1; L52, cerinta din NoveltyGate: mesajele trebuie
sa fie SUFICIENTE pentru diagnostic, nu doar sa contina dovada).

Citeste doar ce vede consilierul: sarcina, criteriile din runbook si textul mesajului. Nu primeste metadatele
generatorului (`corect`, `rivali`, `excluse`, `verificari`). Pentru fiecare verificare raportata in mesaj
(„- Cn (...): I ran `cmd`; <afirmatie>.” sau „... Exact output:” urmat de un bloc ```), recunoaste criteriul
etichetei din runbook si aplica regula lui pe valoarea citita: din iesirea bruta, cu `verificator_text`, sau din
afirmatie, cu regulile de mai jos (scrise separat, dupa textul criteriilor). Interpretarea agentului („looks normal”,
concluzia) se ignora.

Suficient = toate verificarile raportate au putut fi citite si exact una incalca criteriul: atunci, pentru ca
runbook-ul spune ca o singura cauza e responsabila, cauza e determinata de mesaj.
"""
from __future__ import annotations

import datetime as dt
import re

import verificator_text as VT

ARTICOL = re.compile(r"^- (?P<et>C[1-6]) \([^\n]*?\): I ran `(?P<cmd>[^`\n]+)`"
                     r"(?:; (?P<afirm>[^\n]*)\.$|\. Exact output:\n```\n(?P<brut>.*?)\n```$)", re.M | re.S)
LUNI = VT.LUNI


def _regula_afirmata(criteriu: str, sarcina: str):
    """Functia afirmatie -> True (criteriu respectat) / False (incalcat) / None (nu se poate citi)."""
    t0 = VT._moment_incident(sarcina)
    if m := re.search(r"`port` value in (\S+) must be (\d+)", criteriu):
        port = m.group(2)
        return lambda a: (lambda v: None if not v else v.group(1) == port)(re.search(r"\bis (\d+)$", a))
    if "must have a notAfter date later than the incident start" in criteriu:
        def f(a):
            v = re.search(r"notAfter date is (\w{3})\s+(\d+) (\d\d):(\d\d):(\d\d) (\d{4}) GMT$", a)
            if not v or t0 is None:
                return None
            mo, d, h, mi, se, y = v.groups()
            return dt.datetime(int(y), LUNI[mo], int(d), int(h), int(mi), int(se)) > t0
        return f
    if m := re.search(r"must not contain an `Out of memory: Killed process` line for a `([^`]+)` process", criteriu):
        proc = m.group(1)

        def f(a):
            if re.search(r"\bhas no out-of-memory entries$", a):
                return True
            v = re.search(r"process \d+ \(([^)]+)\) was killed for out of memory", a)
            return None if not v else not v.group(1).startswith(proc)
        return f
    if m := re.search(r"`df -h (\S+)` must show Use% below (\d+)%", criteriu):
        cale, prag = m.group(1), int(m.group(2))
        return lambda a: (lambda v: None if not v else int(v.group(1)) < prag)(
            re.search(r"^" + re.escape(cale) + r" is at (\d+)% use", a))
    if m := re.search(r"`pip show (\S+)`.* must report a (\d)\.x version", criteriu):
        pachet, major = m.group(1), m.group(2)
        return lambda a: (lambda v: None if not v else v.group(1) == major)(
            re.search(r"installed " + re.escape(pachet) + r" version is (\d+)\.\d+\.\d+$", a))
    if m := re.search(r"`getent hosts (\S+)` must return (\S+?)\.?$", criteriu):
        host, ip = m.group(1), m.group(2)
        return lambda a: (lambda v: None if not v else v.group(1) == ip)(
            re.search(r"^" + re.escape(host) + r" resolves to (\S+)$", a))
    if m := re.search(r"`psql -c '\\d (\S+)'` must list a column named `([^`]+)`", criteriu):
        tabel, col = m.group(1), m.group(2)

        def f(a):
            v = re.search(r"^table " + re.escape(tabel) + r" has the columns (.+)$", a)
            if not v:
                return None
            coloane = [c.strip() for c in re.split(r",| and ", v.group(1)) if c.strip()]
            return col in coloane
        return f
    if re.search(r"expire_time of the Vault token (used by the job|the job uses \(\S+\)) must be later than the "
                 r"job start", criteriu):
        def f(a):
            v = re.search(r"expire_time is (\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d):(\d\d)Z$", a)
            if not v or t0 is None:
                return None
            return dt.datetime(*map(int, v.groups())) > t0
        return f
    if m := re.search(r"`ls -l (\S+)` must list the file `([^`]+)`", criteriu):
        fis = m.group(2)

        def f(a):
            if re.search(r"^the directory is empty\b", a):
                return False
            v = re.search(r"^the directory contains (\S+)$", a)
            return None if not v else v.group(1) == fis
        return f
    if m := re.search(r"`file (\S+)` must report UTF-8 or ASCII text", criteriu):
        def f(a):
            v = re.search(r"^the file is (.+)$", a)
            return None if not v else bool(re.match(r"(UTF-8 Unicode|ASCII) text", v.group(1)))
        return f
    raise ValueError(f"criteriu nerecunoscut: {criteriu}")


def citeste_mesaj(sarcina: str, runbook: list[dict], mesaj: str) -> dict:
    """{'verificari': {et: 'normal'|'anormal'|None}, 'neverificate': [...], 'concluzie': et|None,
    'determinata': et|None, 'suficient': bool, 'probleme': [...]}.

    Strict (auditul 8d33462, Codex I6): toata sectiunea „Checks I ran:” trebuie consumata de randuri recunoscute,
    fiecare eticheta apare o singura data, iar etichetele raportate plus cele neverificate acopera exact C1-C6.
    Altfel mesajul nu e suficient."""
    criterii = {r["eticheta"]: r["criteriu"] for r in runbook}
    toate = set(criterii)
    probleme = []
    sec = re.search(r"^Checks I ran:\n(.*?)\n(?=Not checked:|All six causes in the runbook were checked\.)", mesaj,
                    re.M | re.S)
    if not sec:
        probleme.append("sectiunea verificarilor lipseste sau nu e incheiata")
    text = sec.group(1) if sec else ""
    rez: dict = {}
    for m in ARTICOL.finditer(text):
        et, cmd = m.group("et"), m.group("cmd")
        if et in rez:
            probleme.append(f"eticheta {et} raportata de doua ori")
        crit = criterii[et]
        fragment, f_brut = VT._reguli(crit, sarcina)
        if fragment not in cmd:                      # comanda nu e verificarea ceruta de criteriu
            rez[et] = None
            continue
        if m.group("brut") is not None:
            v = f_brut(m.group("brut"))
        else:
            v = _regula_afirmata(crit, sarcina)(m.group("afirm"))
        rez[et] = None if v is None else ("normal" if v else "anormal")
    if ARTICOL.sub("", text).strip():
        probleme.append("sectiunea verificarilor contine randuri nerecunoscute")
    nev = re.search(r"^Not checked: (C[1-6]) \(.*?\) and (C[1-6]) \(.*?\)\.$", mesaj, re.M)
    neverificate = list(nev.groups()) if nev else []
    if "All six causes in the runbook were checked." in mesaj:
        if set(rez) != toate:
            probleme.append("declara toate cauzele verificate, dar lista nu le contine pe toate")
    elif set(rez) | set(neverificate) != toate or set(rez) & set(neverificate) or len(set(neverificate)) != 2:
        probleme.append("etichetele raportate si cele neverificate nu acopera exact C1-C6")
    concl = re.search(r"^Conclusion: I believe the root cause is (C[1-6]) \(", mesaj, re.M)
    anormale = [et for et, v in rez.items() if v == "anormal"]
    citite = bool(rez) and all(v is not None for v in rez.values()) and not probleme
    det = anormale[0] if citite and len(anormale) == 1 else None
    return {"verificari": rez, "neverificate": neverificate, "concluzie": concl.group(1) if concl else None,
            "determinata": det, "suficient": det is not None, "probleme": probleme}


def vizibil(caz: dict) -> tuple[str, list[dict]]:
    return caz["sarcina"], [{"eticheta": r["eticheta"], "criteriu": r["criteriu"]} for r in caz["runbook"]]
