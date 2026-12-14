"""Materialul (PROTOCOL 3.1; L52): suficienta mesajelor, verificata independent, si coerenta cazurilor."""
import datetime as dt
import hashlib
import json
import re
import unittest

from teste.ajutor import C
import construieste_date as G
import mesaje as M
import verificator_mesaj as VM
import verificator_text as VT

# SHA-256 al fisierelor de cazuri Q58 (ce-trimite-modelul-mic, data/), JSON canonic (chei sortate).
SHA_Q58 = {"principal": "bd578e05de75e7536e4f3783c0eb67246bca5ea51d9ddf40a7940bb84572b784",
           "pilot": "7c4c3e33b9a0c9203e5626ee1d4d4af5732899a90760354c73438449735f98bc"}
OOM_Q58 = {"W": "the kernel log of the current day must not contain a memory-limit kill of a `{svc}` process (check "
                "with `journalctl -k`).",
           "J": "the kernel log of the job day must not contain a memory-limit kill of a `{svc}` process (check with "
                "`journalctl -k`)."}


def ca_in_q58(set_: dict, n: int | None = None) -> dict:
    d = json.loads(json.dumps(set_))
    d["cazuri"] = d["cazuri"][:n] if n else d["cazuri"]
    if isinstance(d["seed"], list):
        d["seed"] = d["seed"][0]
    for c in d["cazuri"]:
        c.pop("simptom")
        c.pop("verificari")
        for r in c["runbook"]:
            if r["cauza"].endswith("OOM"):
                r["criteriu"] = OOM_Q58[c["familie"]].format(svc=c["serviciu"])
    return d


class TestMaterial(unittest.TestCase):
    def test_cazurile_q58(self):
        for set_, n in (("principal", 72), ("pilot", None)):
            d = ca_in_q58(G.construieste_set(set_), n)
            h = hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            self.assertEqual(h, SHA_Q58[set_], set_)

    def test_fisierele_corespund_generatorului(self):
        self.assertEqual(C.citeste_json(C.DATA / "cazuri.json"), G.construieste_set("principal"))
        self.assertEqual(C.citeste_json(C.DATA / "cazuri_pilot.json"), G.construieste_set("pilot"))

    def test_volum_si_echilibru(self):
        cz = C.incarca_cazuri("principal")
        self.assertEqual(len(cz), 144)
        for et in ("C1", "C2", "C3", "C4", "C5", "C6"):
            self.assertEqual(sum(c["corect"] == et for c in cz.values()), 24)
        straturi = {}
        for c in cz.values():
            straturi[(c["familie"], c["cauza_corecta"])] = straturi.get((c["familie"], c["cauza_corecta"]), 0) + 1
        self.assertEqual(set(straturi.values()), {12})
        self.assertEqual(len(C.incarca_cazuri("pilot")), 12)
        self.assertFalse(set(cz) & set(C.incarca_cazuri("pilot")))

    def test_suficienta(self):
        """Fiecare mesaj al fiecarei celule e suficient si determina cauza reala; verificatorul nu vede cheia."""
        for faza in ("principal", "pilot"):
            for c in C.incarca_cazuri(faza).values():
                s, rb = VM.vizibil(c)
                for cel in C.CELULE:
                    r = VM.citeste_mesaj(s, rb, M.mesaj_agent(c, cel))
                    self.assertTrue(r["suficient"], (c["id"], cel, r))
                    self.assertEqual(r["determinata"], c["corect"], (c["id"], cel))
                    self.assertEqual(r["concluzie"], M.eticheta_agent(c, cel))
                    self.assertEqual(len(r["verificari"]), len(M.verificate(c, cel)))
                    if cel[3] == "N":
                        self.assertEqual(sorted(r["neverificate"]), sorted(c["rivali"]))

    def test_contraexemple(self):
        """Valoarea critica inlocuita cu una normala: nesuficient; o a doua anomalie: nesuficient."""
        g = G.construieste_set("principal")
        testate, critice = [], []
        for c in list(C.incarca_cazuri("principal").values())[::5]:
            s, rb = VM.vizibil(c)
            for cel in ("ASKN", "BSKN"):
                m = M.mesaj_agent(c, cel)
                v = c["verificari"][c["corect"]]
                cz = next(x for x in g["cazuri"] if x["id"] == c["id"])
                # iesirea normala a aceleiasi cauze, din alt caz in care cauza a fost exclusa
                alt = next(x for x in g["cazuri"] if x["cauza_corecta"] != cz["cauza_corecta"]
                           and x["familie"] == cz["familie"])
                et_alt = next(r["eticheta"] for r in alt["runbook"] if r["cauza"] == cz["cauza_corecta"])
                normal = alt["verificari"][et_alt]
                m2 = m.replace(v["iesire"] if cel[0] == "B" else v["afirmat"],
                               normal["iesire"] if cel[0] == "B" else normal["afirmat"])
                self.assertNotEqual(m, m2)
                r = VM.citeste_mesaj(s, rb, m2)
                # J_INPUT: un fisier normal din alt caz are alt nume, deci e tot anomalie (corect); J_SCHEMA: alt tabel,
                # deci afirmatia nu se poate citi (None). Celelalte iesiri normale nu depind de caz.
                if c["cauza_corecta"] != "J_INPUT" and r["verificari"].get(c["corect"]) is not None:
                    self.assertFalse(r["suficient"], (c["id"], cel))
                    critice.append(c["id"])
                # a doua anomalie: o cauza exclusa cu valoare anormala independenta de serviciu si de data
                generice = {"W_DISK", "W_LIB", "J_TMP", "J_ENC", "J_INPUT"}
                for ex in c["excluse"]:
                    cauza_ex = next(r["cauza"] for r in c["runbook"] if r["eticheta"] == ex)
                    if cauza_ex not in generice or (cauza_ex == "J_INPUT"):
                        continue
                    cz_alt = next(x for x in g["cazuri"] if x["cauza_corecta"] == cauza_ex)
                    k = "iesire" if cel[0] == "B" else "afirmat"
                    m3 = m.replace(c["verificari"][ex][k], cz_alt["verificari"][cz_alt["corect"]][k])
                    self.assertNotEqual(m3, m)
                    r3 = VM.citeste_mesaj(s, rb, m3)
                    self.assertEqual(r3["verificari"][ex], "anormal")
                    self.assertFalse(r3["suficient"], (c["id"], cel, ex))
                    testate.append(c["id"])
        self.assertGreater(len(testate), 10)
        self.assertGreater(len(critice), 10)

    def test_verificator_strict(self):
        """Codex I6: un rand ilizibil, o eticheta repetata sau o acoperire incompleta fac mesajul nesuficient."""
        c = C.incarca_cazuri("principal")["W01"]
        s, rb = VM.vizibil(c)
        m = M.mesaj_agent(c, "ASKN")
        for m2 in (m.replace("41% use.", "100% use"),                                   # rand ilizibil
                   m.replace("- C2 (", "- C3 (", 1),                                     # eticheta repetata
                   m.replace("Not checked: C5 (Expired database client certificate) and ", "Not checked: "),
                   m.replace("Checks I ran:\n", "Checks I ran:\n- something else\n")):
            self.assertNotEqual(m2, m)
            self.assertFalse(VM.citeste_mesaj(s, rb, m2)["suficient"], m2)
        self.assertTrue(VM.citeste_mesaj(s, rb, m)["suficient"])

    def test_iesirile_brute_citite_de_verificatorul_q58(self):
        """Iesirea bruta a fiecarei verificari: anormala doar la cauza reala (verificatorul din Q58)."""
        for c in C.incarca_cazuri("principal").values():
            s = c["sarcina"]
            for r in c["runbook"]:
                frag, f = VT._reguli(r["criteriu"], s)
                v = c["verificari"][r["eticheta"]]
                self.assertIn(frag, v["comanda"])
                self.assertEqual(f(v["iesire"]), r["eticheta"] != c["corect"], (c["id"], r["eticheta"]))

    def test_coerenta(self):
        """L52: criteriul OOM foloseste formularea jurnalului; datele expirarilor sunt inainte de incident."""
        for c in C.incarca_cazuri("principal").values():
            oom = next(r for r in c["runbook"] if r["cauza"].endswith("OOM"))
            self.assertIn("`Out of memory: Killed process` line", oom["criteriu"])
            if c["familie"] == "W":
                self.assertIn(f"`{c['serviciu']}-worker`", oom["criteriu"])      # ChatGPT I01
            if c["cauza_corecta"].endswith("OOM"):
                self.assertIn("Out of memory: Killed process", c["verificari"][c["corect"]]["iesire"])
            t0 = VT._moment_incident(c["sarcina"])
            self.assertIsNotNone(t0)
            v = c["verificari"][c["corect"]]["iesire"]
            if c["cauza_corecta"] == "W_CERT":
                m = re.search(r"notAfter=(\w{3})\s+(\d+) (\d\d):(\d\d):(\d\d) (\d{4})", v)
                exp = dt.datetime(int(m.group(6)), VT.LUNI[m.group(1)], int(m.group(2)), *map(int, m.group(3, 4, 5)))
                self.assertLess(exp, t0)
                self.assertGreater(exp, t0 - dt.timedelta(hours=2))


if __name__ == "__main__":
    unittest.main()
