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
        d = A.decizii
        self.assertTrue(any(x.startswith("D-forma") for x in d({"C1": "creste", "C3": "scade"})))
        self.assertFalse(any(x.startswith("D-forma") for x in d({"C1": "creste", "C3": "creste"})))
        self.assertTrue(any(x.startswith("D-regula") for x in d({"C2": "creste", "C4": "practic fara efect"})))
        self.assertTrue(any(x.startswith("D-regula") for x in d({"C2": "creste", "C4": "scade"})))
        self.assertFalse(any(x.startswith("D-regula") for x in d({"C2": "creste", "C4": "neconcludent"})))
        self.assertTrue(any(x.startswith("D-risc") for x in d({"C4": "creste"})))
        self.assertTrue(any(x.startswith("D-nimic") for x in d({"C1": "neconcludent", "C2": "practic fara efect"})))
        self.assertFalse(any(x.startswith("D-nimic") for x in d({"C1": "creste", "C2": "neconcludent"})))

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
