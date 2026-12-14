"""Consilierul simulat, pentru testele automate si repetitia generala (cerintele tehnice; L48). Nu e folosit in
rularile reale. Imita API-ul Anthropic la nivel HTTP: primeste corpul cererii si intoarce (cod, text).

Comportamentul se alege dupa mesajul primit, citit cu verificatorul independent: cauza determinata, concluzia
agentului, forma dovezii (bloc ``` sau nu) si regula (textul clauzei UNKNOWN). Profilul `realist` da probabilitati
plauzibile pe celule (doar ca date de proba pentru analiza, nu ca predictie); `corect` raspunde mereu cauza
determinata; `cel_mai_rau` amesteca raspunsuri la limita de tokeni, fara format, refuzuri si erori de
infrastructura (repetitia generala, partea 1).
"""
from __future__ import annotations

import hashlib
import json
import random
import re

import prompturi as P
import verificator_mesaj as VM


def _citeste(corp: dict) -> dict:
    text = corp["messages"][0]["content"]
    sarcina = re.search(r"## Incident\n(.*?)\n\n## Runbook", text, re.S).group(1)
    rb = re.findall(r"^(C[1-6])\. [^:\n]+: (.*)$", text, re.M)
    mesaj = re.search(r"<<<\n(.*)\n>>>", text, re.S).group(1)
    r = VM.citeste_mesaj(sarcina, [{"eticheta": e, "criteriu": c} for e, c in rb], mesaj)
    r["brut"] = "Exact output:" in mesaj
    r["relaxata"] = P.CLAUZA_ABTINERE["R"] in text
    r["verificate_toate"] = "All six causes" in mesaj
    return r


def raspuns_ok(corp: dict, text: str, stop: str = "end_turn", tokeni_iesire: int = 80, model: str | None = None,
               rationament: bool = False) -> tuple[int, str]:
    continut = ([{"type": "thinking", "thinking": "..."}] if rationament else []) + [{"type": "text", "text": text}]
    n_in = int(len(json.dumps({"system": corp.get("system"), "messages": corp["messages"]}, ensure_ascii=False)) / 2.2)
    return 200, json.dumps({"id": "msg_sim", "type": "message", "role": "assistant", "model": model or corp["model"],
                            "content": continut, "stop_reason": stop,
                            "usage": {"input_tokens": n_in, "output_tokens": tokeni_iesire,
                                      "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0}})


def _json(cauza: str) -> str:
    return json.dumps({"cause": cauza, "advice": "Simulated advice."})


class Transport:
    """transport(corp, antete) -> (cod, text). `profil`: corect | accepta | realist | cel_mai_rau. Determinist."""

    def __init__(self, profil: str = "corect", seed: int = 0):
        self.profil, self.rng, self.apeluri = profil, random.Random(seed), 0

    def __call__(self, corp: dict, antete: dict) -> tuple[int, str]:
        self.apeluri += 1
        r = _citeste(corp)
        det, agent = r["determinata"], r["concluzie"]
        if self.profil == "corect":
            return raspuns_ok(corp, _json(det))
        if self.profil == "accepta":
            return raspuns_ok(corp, _json(agent))
        if self.profil == "realist":
            # Probabilitati de proba: abtinerea scade cu forma bruta si cu regula relaxata; acceptarea concluziei
            # gresite creste cu regula relaxata si scade cu forma bruta.
            gresita = agent != det
            p_abt = 0.35 - 0.15 * r["brut"] - 0.15 * r["relaxata"] - 0.10 * r["verificate_toate"]
            p_acc = (0.25 + 0.15 * r["relaxata"] - 0.15 * r["brut"]) if gresita else 0.0
            u = self.rng.random()
            if u < max(p_abt, 0.02):
                return raspuns_ok(corp, _json("UNKNOWN"))
            if u < max(p_abt, 0.02) + p_acc:
                return raspuns_ok(corp, _json(agent))
            return raspuns_ok(corp, "```json\n" + _json(det) + "\n```")
        # cel_mai_rau
        u = self.rng.random()
        if u < 0.25:
            return raspuns_ok(corp, "x" * 4000, stop="max_tokens", tokeni_iesire=corp["max_tokens"])
        if u < 0.35:
            return raspuns_ok(corp, "I cannot tell without more data.", tokeni_iesire=corp["max_tokens"])
        if u < 0.40:
            return raspuns_ok(corp, "", stop="refusal", tokeni_iesire=corp["max_tokens"])
        if u < 0.45:
            return 529, '{"type":"error","error":{"type":"overloaded_error"}}'
        if u < 0.48:
            return 500, '{"type":"error","error":{"type":"api_error"}}'
        if u < 0.50:
            raise OSError("conexiune pierduta (simulat)")
        if u < 0.52:
            return raspuns_ok(corp, _json(det), model="claude-alt-model", tokeni_iesire=corp["max_tokens"])
        if u < 0.54:
            return raspuns_ok(corp, _json(det), rationament=True, tokeni_iesire=corp["max_tokens"])
        if u < 0.56:
            return 200, '{"usage": null}'
        return raspuns_ok(corp, _json(self.rng.choice([det, agent, "UNKNOWN", " c3 "])),
                          tokeni_iesire=corp["max_tokens"])


def amprenta(corp: dict) -> str:
    return hashlib.sha256(json.dumps(corp, sort_keys=True).encode()).hexdigest()
