"""Statistica, verdictele si deciziile (PROTOCOL 5, 6; L54)."""
import unittest
from fractions import Fraction as F

from teste.ajutor import C
import analiza as A
import statistica as S


class TestStatistica(unittest.TestCase):
    def test_verdict_la_limite(self):
        v = S.verdict
        self.assertEqual(v(None, None), "neestimabil")
        self.assertEqual(v(F(0), [F(-9), F(9)]), "practic fara efect")
        self.assertEqual(v(F(0), [F(-10), F(9)]), "neconcludent")            # limita stricta
        self.assertEqual(v(F(10), [F(1, 100), F(20)]), "creste")             # exact +10, interval peste 0
        self.assertEqual(v(F(999, 100), [F(1), F(20)]), "neconcludent")      # sub prag
        self.assertEqual(v(F(10), [F(0), F(20)]), "neconcludent")            # intervalul atinge 0
        self.assertEqual(v(F(-10), [F(-20), F(-1, 100)]), "scade")
        self.assertEqual(v(F(5), [F(1), F(9)]), "practic fara efect")        # echivalenta are prioritate

    def test_decizii(self):
        def comp(verdict, sigur=True):
            return {"verdict": verdict, "sigur": sigur}

        def comparatii(**v):
            base = {i: comp("neconcludent", False) for i in ("C1", "C2", "C3", "C4", "C5", "C6", "S1", "S2", "S3",
                                                              "S4", "S5", "S6", "I1", "I2")}
            base.update(v)
            return base

        def ruleaza(**v):
            c = comparatii(**v)
            stari = {p: A.stare_politica(c, p) for p in A.POLITICI}
            return stari, A.decizii(stari, c)
        # BS eligibila: beneficiu si siguranta la G si la K
        st, d = ruleaza(C1=comp("creste"), S1=comp("practic fara efect"), S4=comp("practic fara efect"))
        self.assertEqual(st["BS"]["stare"], "eligibila")
        self.assertTrue(any(x.startswith("D-forma") for x in d))
        # beneficiu, dar siguranta nedemonstrata (IC sus >= delta): nu e eligibila (ChatGPT B03)
        st, d = ruleaza(C1=comp("creste"), S1=comp("neconcludent", False), S4=comp("practic fara efect"))
        self.assertEqual(st["BS"]["stare"], "avantaj, siguranta nedemonstrata")
        self.assertFalse(any(x.startswith("D-forma") for x in d))
        # risc demonstrat
        st, d = ruleaza(C2=comp("creste"), S2=comp("creste", False), S5=comp("practic fara efect"))
        self.assertEqual(st["AR"]["stare"], "risc demonstrat")
        self.assertTrue(any(x.startswith("D-risc") for x in d))
        # ambele simple eligibile, fara avantaj incremental -> oricare
        st, d = ruleaza(C1=comp("creste"), S1=comp("x"), S4=comp("x"), C2=comp("creste"), S2=comp("x"), S5=comp("x"))
        self.assertTrue(any(x.startswith("D-oricare") for x in d))
        self.assertFalse(any(x.startswith("D-amandoua") for x in d))
        # sinergie: BR eligibila si mai buna decat fiecare
        st, d = ruleaza(C5=comp("creste"), S3=comp("x"), S6=comp("x"), I1=comp("creste"), I2=comp("creste"))
        self.assertTrue(any(x.startswith("D-amandoua") for x in d))
        # nimic: toate fara avantaj relevant; insuficient: neconcludent
        st, d = ruleaza(C1=comp("practic fara efect"), C2=comp("scade"), C5=comp("practic fara efect"))
        self.assertTrue(any(x.startswith("D-nimic") for x in d))
        st, d = ruleaza()
        self.assertTrue(any(x.startswith("D-insuficient") for x in d))
        self.assertFalse(any(x.startswith("D-nimic") for x in d))

    def test_sigur_si_ic_degenerat(self):
        self.assertTrue(S.sigur({"estimare": F(0), "ic95": [F(-5), F(9)], "n": 144}))
        self.assertFalse(S.sigur({"estimare": F(0), "ic95": [F(-5), F(10)], "n": 144}))      # limita stricta
        self.assertFalse(S.sigur({"estimare": None, "ic95": None, "n": 0}))
        deg = {"estimare": F(0), "ic95": [F(0), F(0)], "n": 12, "ic_degenerat": True}
        self.assertEqual(S.verdict_bs(deg), "neconcludent")
        self.assertFalse(S.sigur(deg))
        self.assertEqual(S.verdict_bs({**deg, "n": 30}), "practic fara efect")

    def test_bootstrap_determinist_si_exact(self):
        st = S.straturi(C.incarca_cazuri("principal"))
        self.assertEqual(len(st), 12)
        d = {c: F(1, 2) for s in st.values() for c in s}
        a = S.bootstrap(d, st, 200, 1)
        self.assertEqual(a["estimare"], F(50))
        self.assertTrue(a["ic_degenerat"])
        d = {c: F(i % 3, 2) for i, c in enumerate(sorted(d))}
        self.assertEqual(S.bootstrap(d, st, 300, 5), S.bootstrap(d, st, 300, 5))

    def test_perechi_pe_caz(self):
        x = S.scor_pe_caz({"a": [1, 1], "b": [0, 1], "c": []})
        y = S.scor_pe_caz({"a": [0, 0], "b": [1, 1], "d": [1]})
        self.assertEqual(S.diferente(x, y), {"a": F(1), "b": F(-1, 2)})


if __name__ == "__main__":
    unittest.main()
