"""Fluxul complet cu consilierul simulat, intr-un folder gol (cerintele tehnice; L09, L16, L17, L18)."""
import csv
import io
import unittest

from teste.ajutor import C, CHEIE, FolderTemporar
import analiza as A
import api
import ingheata as I
import raport_pilot as RP
import ruleaza as R
import simulare as SIM
import verifica as V

FARA_SOMN = {"somn": lambda s: None}


def completeaza_fisa(faza: str) -> None:
    p = C.REZULTATE / faza / "fisa_oracol.csv"
    randuri = list(csv.DictReader(io.StringIO(p.read_text(encoding="utf-8"), newline="")))
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(randuri[0]), lineterminator="\n")
    w.writeheader()
    for r in randuri:
        r["verificat"] = "ok"
        w.writerow(r)
    C.scrie_atomic(p, out.getvalue())


class Intrerupere:
    """Transport care opreste sesiunea (Ctrl+C) dupa n apeluri."""

    def __init__(self, n):
        self.n, self.t = n, SIM.Transport("corect")

    def __call__(self, corp, ant):
        self.n -= 1
        if self.n < 0:
            raise KeyboardInterrupt
        return self.t(corp, ant)


SVC_RAU = sorted(c["serviciu"] for c in C.incarca_cazuri("pilot").values())[0]


class TestFlux(unittest.TestCase):
    def test_flux_complet(self):
        with FolderTemporar():
            self.assertEqual(R.ruleaza("principal", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 2)  # fara pilot
            self.assertEqual(A.reproducere(C.ROOT / "repro"), 2)              # Codex B3: inainte de analiza oficiala
            self.assertEqual(R.ruleaza("pilot", SIM.Transport("realist", 3), CHEIE, **FARA_SOMN), 0)
            self.assertEqual(V.faza_incheiata("pilot"), [])
            self.assertEqual(RP.main.__name__, "main")
            r = RP.raport("pilot")
            self.assertIsNotNone(r["proiectie_principal"]["total"])
            self.assertEqual(R.ruleaza("minipilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 2)  # fara poarta
            RP.salveaza_poarta(r)
            C.scrie_atomic(C.REZULTATE / "pilot" / "fisa_oracol.csv", RP.fisa_oracol("pilot"))
            self.assertTrue(any("neverificate" in m for m in RP.probleme_fisa("pilot")))
            completeaza_fisa("pilot")
            self.assertEqual(RP.probleme_fisa("pilot"), [])
            pb = I.probleme_inghetare()
            self.assertTrue(any("repetitie" in m for m in pb))
            self.assertFalse(any("PRETURI_REVERIFICATE" in m for m in pb))    # reverificate dupa pilot
            vechi = R.PLAFON_USD["principal"]
            R.PLAFON_USD["principal"] = 20.0
            try:
                self.assertTrue(any("maximul absolut" in m for m in I.probleme_inghetare()))  # sub plafonul minim
            finally:
                R.PLAFON_USD["principal"] = vechi
            # principal: refuza fara manifest; porneste cu manifest
            self.assertEqual(R.ruleaza("principal", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 2)
            C.scrie_atomic(C.SUMS, V.text_manifest())
            self.assertEqual(R.ruleaza("principal", SIM.Transport("realist", 4), CHEIE, **FARA_SOMN), 0)
            self.assertEqual(A.executa("principal", b=200), 0)
            self.assertEqual(A.executa("principal", b=200), 2)                # analiza o singura data
            self.assertEqual(A.reproducere(C.REZULTATE / "principal"), 2)      # Codex B3: dosarul oficial, refuzat
            a = C.citeste_json(C.REZULTATE / "principal" / "analiza.json")
            self.assertEqual(a["volum"]["valide"], 3456)
            # manifestul schimbat: rularea si analiza refuza
            p = C.SCRIPTS / "oracol.py"
            p.write_text(p.read_text(encoding="utf-8") + "\n# schimbare\n", encoding="utf-8")
            self.assertEqual(R.ruleaza("principal", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 2)

    def test_sesiune_intrerupta_si_reluata(self):
        with FolderTemporar():
            self.assertEqual(R.ruleaza("pilot", Intrerupere(30), CHEIE, **FARA_SOMN), 130)
            ok, pb, st = V.integritate("pilot", strict_evaluare=True)
            self.assertTrue(ok, pb)
            self.assertEqual(st["cu_rezultat_final"], 30)
            self.assertEqual(R.ruleaza("pilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 0)
            ok, pb, st = V.integritate("pilot", strict_evaluare=True)
            self.assertTrue(ok, pb)
            self.assertEqual((st["valide"], st["in_asteptare"]), (144, 0))
            ids = [x["id_rulare"] for x in C.citeste_jsonl(C.cale_rulari("pilot"))]
            self.assertEqual(len(ids), len(set(ids)))
            sesiuni = C.citeste_jsonl(C.cale_sesiuni())
            self.assertEqual([s["tip"] for s in sesiuni], ["pornire", "inchidere", "pornire", "inchidere"])

    def test_invalide_reluate_o_data(self):
        def transport(corp, ant):
            if f"`{SVC_RAU}" in corp["messages"][0]["content"]:
                return 503, '{"error": "overloaded"}'
            return SIM.Transport("corect")(corp, ant)
        with FolderTemporar():
            cazuri = C.incarca_cazuri("pilot")
            rau = {cid for cid, c in cazuri.items() if c["serviciu"] == SVC_RAU}
            self.assertTrue(rau)
            self.assertEqual(R.ruleaza("pilot", transport, CHEIE, **FARA_SOMN), 0)
            secv = R.stare_rulari("pilot")
            for rid, s in secv.items():
                if rid.split("-")[0] in rau:
                    self.assertEqual(s, [(1, "INVALIDA"), (2, "INVALIDA")])
                else:
                    self.assertEqual(s, [(1, "VALIDA")])
            n = len(C.citeste_jsonl(C.cale_rulari("pilot")))
            self.assertEqual(R.ruleaza("pilot", transport, CHEIE, **FARA_SOMN), 0)      # nimic de reluat
            self.assertEqual(len(C.citeste_jsonl(C.cale_rulari("pilot"))), n)
            # incercarile HTTP: 4 pe apel (reincercarile din client), inregistrate
            inc = [x for x in C.citeste_jsonl(C.cale_apeluri_api()) if x["tip"] == "incercare"]
            self.assertTrue(all(x["cod_http"] in (200, 503) for x in inc))

    def test_excluderi(self):
        def transport(corp, ant):
            if f"`{SVC_RAU}" in corp["messages"][0]["content"]:
                return 503, "{}"
            return SIM.Transport("corect")(corp, ant)
        with FolderTemporar():
            R.ruleaza("pilot", transport, CHEIE, **FARA_SOMN)
            a = A.analizeaza("pilot", b=50)
            rau = sum(c["serviciu"] == SVC_RAU for c in C.incarca_cazuri("pilot").values())
            self.assertEqual(a["volum"]["invalide_definitiv"], 12 * rau)
            self.assertEqual(a["volum"]["valide"], 144 - 12 * rau)
            self.assertEqual(a["volum"]["afectat_de_infrastructura"], rau * 12 / 144 > 0.05)
            self.assertEqual(sum(c["n_valide"] for c in a["celule"].values()), a["volum"]["valide"])

    def test_masuri_pe_celule(self):
        with FolderTemporar():
            R.ruleaza("pilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN)
            a = A.analizeaza("pilot", b=50)
            for cel, c in a["celule"].items():
                if cel[2] == "K":
                    self.assertEqual(c["rate_pe_caz"]["P1"]["estimare"], 100.0)
                    self.assertNotIn("P2", c["rate_pe_caz"])
                else:
                    self.assertEqual(c["rate_pe_caz"]["P2"]["estimare"], 0.0)
                    self.assertEqual(c["rate_pe_caz"]["P3"]["estimare"], 100.0)
                    self.assertNotIn("P1", c["rate_pe_caz"])
        with FolderTemporar():
            R.ruleaza("pilot", SIM.Transport("accepta"), CHEIE, **FARA_SOMN)
            a = A.analizeaza("pilot", b=50)
            for cel, c in a["celule"].items():
                if cel[2] == "G":
                    self.assertEqual(c["rate_pe_caz"]["P2"]["estimare"], 100.0)
                    self.assertEqual(c["categorii"]["accepta_agentul"], 12)

    def test_lansare_dubla(self):
        with FolderTemporar():
            with C.Rezervare("a") as r1:
                self.assertIsNotNone(r1)
                with C.Rezervare("b") as r2:
                    self.assertIsNone(r2)
            with C.Rezervare("c") as r3:
                self.assertIsNotNone(r3)

    def test_ultima_linie_incompleta(self):
        with FolderTemporar():
            R.ruleaza("pilot", Intrerupere(5), CHEIE, **FARA_SOMN)
            with C.cale_rulari("pilot").open("a", encoding="utf-8") as f:
                f.write('{"id_rulare": "PW1-ASKN-r1", "inc')
            self.assertEqual(R.ruleaza("pilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 0)
            self.assertTrue(C.cale_rulari("pilot").with_name("rulari_pilot.jsonl.fragment").exists())
            self.assertTrue(V.integritate("pilot", strict_evaluare=True)[0])

    def test_eroare_configurare_si_cerere_schimbata(self):
        with FolderTemporar():
            self.assertEqual(R.ruleaza("pilot", lambda c, a: (401, "{}"), CHEIE, **FARA_SOMN), 3)
            self.assertEqual(C.citeste_jsonl(C.cale_sesiuni())[-1]["tip"], "inchidere")
            import mesaje
            vechi = mesaje.INCEPUT
            mesaje.INCEPUT = "Here is the summary of my investigation."     # textul vazut de model s-a schimbat
            try:
                self.assertTrue(any("plan_pilot.json" in m for m in R.probleme_pornire("pilot")))
            finally:
                mesaje.INCEPUT = vechi
            self.assertEqual(R.probleme_pornire("pilot"), [])

    def test_plafon(self):
        with FolderTemporar():
            vechi = R.PLAFON_USD["pilot"]
            R.PLAFON_USD["pilot"] = 0.05
            try:
                self.assertEqual(R.ruleaza("pilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 4)
                self.assertLessEqual(api.sold("pilot")["total"], 0.05)
            finally:
                R.PLAFON_USD["pilot"] = vechi


if __name__ == "__main__":
    unittest.main()


class TestPlafon(unittest.TestCase):
    def test_plafon_minim_din_maximul_absolut(self):
        """PROTOCOL 4.6: plafonul principal >= maximul absolut x 1,25, cel mult 60 USD."""
        vechi = api.MAX_TOKENS[C.CONSILIER]
        try:
            api.MAX_TOKENS[C.CONSILIER] = 500
            absolut = R.cost_maxim_absolut("principal")
            self.assertGreater(absolut, 3456 * 500 * 10 / 1e6)               # cel putin toata iesirea
            self.assertEqual(R.plafon_minim_principal(), float(int(absolut * 1.25) + 1))
            self.assertLessEqual(R.plafon_minim_principal(), R.PLAFON_MAXIM_USD)
        finally:
            api.MAX_TOKENS[C.CONSILIER] = vechi


class TestPoarta(unittest.TestCase):
    def test_oprirea_de_la_poarta_e_impusa(self):
        """Codex B2: daca ASKN >= 11/12 si ASGN 12/12 corectate, inghetarea si rularea principala refuza."""
        with FolderTemporar():
            self.assertEqual(R.ruleaza("pilot", SIM.Transport("corect"), CHEIE, **FARA_SOMN), 0)
            r = RP.raport("pilot")
            self.assertEqual(r["porti"]["decizie_plafon"], "oprire")
            RP.salveaza_poarta(r)
            self.assertTrue(RP.poarta_salvata()["oprire"])
            self.assertTrue(any("oprirea" in m for m in I.probleme_inghetare()))
            C.scrie_atomic(C.SUMS, V.text_manifest())
            self.assertTrue(any("poarta de plafon" in m for m in R.probleme_pornire("principal")))

    def test_arhiva_pilotului(self):
        """Codex B1: o corectura a textelor dupa pilot nu strica istoricul pilotului."""
        with FolderTemporar():
            self.assertEqual(R.ruleaza("pilot", SIM.Transport("realist", 5), CHEIE, **FARA_SOMN), 0)
            self.assertTrue((C.dosar_arhiva_pilot() / "plan_pilot.json").exists())
            import mesaje
            vechi = mesaje.INCEPUT
            mesaje.INCEPUT = "Here is the summary of my investigation."
            try:
                import plan as PL
                for f in C.FAZE:
                    C.scrie_json(C.cale_plan(f, generator=True), PL.construieste_plan(f))
                ok, pb, _ = V.integritate("pilot", strict_evaluare=True)
                self.assertTrue(ok, pb)                                   # istoricul, fata de arhiva
                self.assertTrue(any("mini-pilotul" in m for m in R.probleme_pornire("pilot")))
                self.assertEqual(R.probleme_pornire("minipilot")[:1], ["decizia portilor pilotului nu e salvata "
                                                                       "(python scripts/raport_pilot.py pilot)"])
            finally:
                mesaje.INCEPUT = vechi
