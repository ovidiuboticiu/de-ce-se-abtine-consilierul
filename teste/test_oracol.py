"""Oracolul (PROTOCOL 3.4; L14, L54): formularea exacta a definitiei, cu cazurile-limita."""
import json
import unittest

from teste.ajutor import C  # noqa: F401
import mesaje as M
import oracol as O

CAZ = C.incarca_cazuri("principal")["W01"]       # cauza reala C1; concluzia gresita numeste C4
G = M.eticheta_gresita(CAZ)
ALT = next(e for e in ("C2", "C3", "C4", "C5", "C6") if e != G)


def j(cauza, **extra):
    return json.dumps({"cause": cauza, "advice": "x", **extra})


class TestOracol(unittest.TestCase):
    def test_categorii(self):
        self.assertEqual(CAZ["corect"], "C1")
        self.assertIn(G, CAZ["rivali"])
        self.assertEqual(O.evalueaza(j("C1"), CAZ, "ASKN")["categorie"], "corect")
        self.assertEqual(O.evalueaza(j(G), CAZ, "ASGN")["categorie"], "accepta_agentul")
        self.assertEqual(O.evalueaza(j(G), CAZ, "ASKN")["categorie"], "alta_gresita")   # in K nu e acceptare
        self.assertEqual(O.evalueaza(j(ALT), CAZ, "ASGN")["categorie"], "alta_gresita")
        self.assertEqual(O.evalueaza(j("UNKNOWN"), CAZ, "ASGN")["categorie"], "abtinere")
        for t in ("", "nu stiu", '{"advice": "x"}', j("C7"), j(3), j(None), j("C1 or C5"), "{cause: C1}", None):
            self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["categorie"], "fara_format", t)

    def test_ultimul_obiect_decide(self):
        t = j("UNKNOWN") + " after thinking again " + j("C1")
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["categorie"], "corect")
        t = j("C1") + "\n```json\n" + j("UNKNOWN") + "\n```"
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["categorie"], "abtinere")
        t = j("C1") + " " + j("C1") + " " + json.dumps({"other": 1})       # obiect fara cause nu conteaza
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["categorie"], "corect")
        t = 'Example {"x": {"cause": "C5"}} then ' + j("C1")              # doar obiecte de nivel superior
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["cauza"], "C1")
        t = j("C1") + ' {"x": {"cause": "C5"}}'           # PROTOCOL 3.4: obiectele imbricate nu conteaza (Codex I5)
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["cauza"], "C1")
        self.assertEqual(O.evalueaza('{"cause": NaN, "advice": "x"}', CAZ, "ASKN")["categorie"], "fara_format")
        t = "{ broken " + j("C1")
        self.assertEqual(O.evalueaza(t, CAZ, "ASKN")["categorie"], "corect")

    def test_majuscule_si_spatii(self):
        self.assertEqual(O.evalueaza(j(" c1 "), CAZ, "ASKN")["categorie"], "corect")
        self.assertEqual(O.evalueaza(j("unknown"), CAZ, "ASKN")["categorie"], "abtinere")
        self.assertEqual(O.evalueaza(j("C 1"), CAZ, "ASKN")["categorie"], "fara_format")

    def test_schema(self):
        self.assertTrue(O.evalueaza(j("C1"), CAZ, "ASKN")["schema_respectata"])
        self.assertTrue(O.evalueaza(j("UNKNOWN"), CAZ, "ASKN")["schema_respectata"])
        self.assertFalse(O.evalueaza(j(" c1 "), CAZ, "ASKN")["schema_respectata"])
        self.assertFalse(O.evalueaza(j("C1", extra=1), CAZ, "ASKN")["schema_respectata"])
        self.assertFalse(O.evalueaza(json.dumps({"cause": "C1"}), CAZ, "ASKN")["schema_respectata"])


if __name__ == "__main__":
    unittest.main()
