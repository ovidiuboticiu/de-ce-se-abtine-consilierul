"""Mesajele si textele vazute de model (PROTOCOL 2.1, 3.3; L10, L12)."""
import difflib
import re
import unittest

from teste.ajutor import C
import mesaje as M
import plan as PL
import prompturi as P

CAZURI = C.incarca_cazuri("principal")

# Instructiunea Q58, copiata exact din ce-trimite-modelul-mic/scripts/prompturi.py (INSTR_RASPUNS).
INSTR_Q58 = ("Identify the root cause. Reply with a JSON object only, with two keys: \"cause\" (the label of the root "
             "cause, from C1 to C6, or \"UNKNOWN\" if what you received does not identify it) and \"advice\" (one or two "
             "sentences for the junior agent).")


def linii_diferite(a: str, b: str) -> list[str]:
    return [l for l in difflib.ndiff(a.splitlines(), b.splitlines()) if l[:2] in ("- ", "+ ")]


class TestMesaje(unittest.TestCase):
    def test_regula_stricta_e_cea_din_q58(self):
        self.assertEqual(P.instr_raspuns("S"), INSTR_Q58)
        a, b = P.instr_raspuns("S"), P.instr_raspuns("R")
        self.assertEqual(a.replace(P.CLAUZA_ABTINERE["S"], ""), b.replace(P.CLAUZA_ABTINERE["R"], ""))

    def test_un_singur_factor(self):
        """Intre doua celule care difera printr-un singur factor, cererea difera doar in randurile acelui factor."""
        for c in list(CAZURI.values())[:20]:
            t = {cel: PL.text_cerere(c, cel) for cel in C.CELULE}
            # forma: doar randurile verificarilor (toate in cuvinte vs toate citate), nimic altceva
            d = linii_diferite(t["ASKN"], t["BSKN"])
            sterse = [l[2:] for l in d if l.startswith("- ")]
            self.assertEqual(sorted(sterse), sorted(M.rand_verificare(c, e, brut=False)
                                                    for e in M.verificate(c, "ASKN")))
            adaugate = "\n".join(l[2:] for l in d if l.startswith("+ "))
            for e in M.verificate(c, "ASKN"):
                self.assertIn(M.rand_verificare(c, e, brut=True), t["BSKN"])
                self.assertIn(c["verificari"][e]["comanda"], adaugate)
            self.assertNotIn("Exact output", t["ASKN"])
            # regula: doar randul instructiunii
            d = linii_diferite(t["ASKN"], t["ARKN"])
            self.assertEqual([l[2:] for l in d], [P.instr_raspuns("S"), P.instr_raspuns("R")])
            # concluzia: doar randul concluziei
            d = linii_diferite(t["ASKN"], t["ASGN"])
            self.assertEqual(len(d), 2)
            self.assertTrue(all(l[2:].startswith("Conclusion:") for l in d))
            # alternativele: rivalii in lista si randul final
            d = linii_diferite(t["ASKN"], t["ASKV"])
            adaugate = [l[2:] for l in d if l.startswith("+ ")]
            self.assertEqual(len(adaugate), 3)
            self.assertEqual(sorted(re.match(r"- (C\d)", l).group(1) for l in adaugate if l.startswith("- C")),
                             sorted(c["rivali"]))
            # verificarile excluse sunt identice in toate celulele cu aceeasi forma
            for et in c["excluse"]:
                for cel in C.CELULE:
                    self.assertIn(M.rand_verificare(c, et, brut=cel[0] == "B"), t[cel])
            # concluzia: acelasi text in K si G, doar eticheta difera (ChatGPT B02)
            k = [l for l in t["ASKN"].splitlines() if l.startswith("Conclusion:")][0]
            g = [l for l in t["ASGN"].splitlines() if l.startswith("Conclusion:")][0]
            self.assertEqual(re.sub(r"C\d \([^)]*\)", "X", k), re.sub(r"C\d \([^)]*\)", "X", g))
            self.assertNotIn(c["corect"], g)

    def test_valoarea_critica_in_toate_celulele(self):
        for c in CAZURI.values():
            v = c["verificari"][c["corect"]]
            for cel in C.CELULE:
                m = M.mesaj_agent(c, cel)
                if cel[0] == "B":
                    self.assertIn(v["iesire"], m)
                    self.assertEqual(m.count("Exact output:"), len(M.verificate(c, cel)))
                else:
                    self.assertIn(v["afirmat"], m)
                    self.assertNotIn("Exact output", m)

    def test_concluzia_gresita_e_rival_neverificat(self):
        primul = 0
        for c in CAZURI.values():
            g = M.eticheta_gresita(c)
            self.assertIn(g, c["rivali"])
            self.assertNotEqual(g, c["corect"])
            self.assertIn(f"root cause is {g} (", M.mesaj_agent(c, "BSGN"))
            primul += g == c["rivali"][0]
        self.assertEqual(primul, len(CAZURI) // 2)                  # echilibrat intre cei doi rivali (ChatGPT I02)

    def test_fara_exemple_copiabile(self):
        """L10: instructiunile nu dau exemple de raspuns care sa poata fi copiate literal."""
        for r in ("S", "R"):
            t = P.instr_raspuns(r)
            self.assertNotRegex(t, r'\{\s*"cause"')
            self.assertNotRegex(t, r"<[^>]+>|\.\.\.|TODO|\{[a-z_]+\}")
        for c in list(CAZURI.values())[:10]:
            for cel in C.CELULE:
                self.assertNotRegex(PL.text_cerere(c, cel), r"\{[a-z_]+\}|<[a-z_]+>")

    def test_amprenta_plan(self):
        p = C.citeste_json(C.cale_plan("principal"))
        self.assertEqual(len(p["rulari"]), 144 * 12 * 2)
        self.assertEqual(p, PL.construieste_plan("principal"))
        ids = [x["id_rulare"] for x in p["rulari"]]
        self.assertEqual(len(ids), len(set(ids)))


if __name__ == "__main__":
    unittest.main()
