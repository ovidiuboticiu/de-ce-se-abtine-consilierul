"""Clientul API (PROTOCOL 4; L05, L07, L15, L42): validarea raspunsului, registrul, garda de cost."""
import json
import unittest

from teste.ajutor import C, CHEIE, FolderTemporar
import api
import simulare as SIM

CORP = api.cerere(C.CONSILIER, "sys", [{"role": "user", "content": "## Incident\nx"}])


def raspuns(**k):
    r = {"id": "m", "model": C.CONSILIER, "content": [{"type": "text", "text": "{}"}], "stop_reason": "end_turn",
         "usage": {"input_tokens": 800, "output_tokens": 150}}
    r.update(k)
    return r


class TestApi(unittest.TestCase):
    def test_cererea(self):
        self.assertEqual(CORP["model"], "claude-sonnet-5-5")
        for k in ("temperature", "top_p", "top_k"):
            self.assertNotIn(k, CORP)
        self.assertEqual(CORP["thinking"], {"type": "between_tools"})

    def test_validare(self):
        self.assertEqual(api.interpreteaza(raspuns(), C.CONSILIER, 1.0)["cost"], 0.0031)
        for r, etapa in ((raspuns(model="alt"), "provenienta"),
                         (raspuns(content=[{"type": "thinking", "thinking": "x"}, {"type": "text", "text": "{}"}]),
                          "rationament"),
                         (raspuns(stop_reason="pause_turn"), "oprire"),
                         (raspuns(usage=None), "structura"), ([], "structura")):
            with self.assertRaises(api.EroareInfrastructura) as e:
                api.interpreteaza(r, C.CONSILIER, 1.0)
            self.assertEqual(e.exception.detalii["etapa"], etapa)
        for r in (raspuns(content=[{"type": "text", "text": None}]),
                  raspuns(usage={"input_tokens": -1000, "output_tokens": 5}),
                  raspuns(usage={"input_tokens": 10, "output_tokens": 5, "cache_read_input_tokens": -1}),
                  raspuns(usage={"input_tokens": True, "output_tokens": 5})):      # Codex I2
            with self.assertRaises(api.EroareInfrastructura):
                api.interpreteaza(r, C.CONSILIER, 1.0)
        for s in ("max_tokens", "refusal"):
            self.assertEqual(api.interpreteaza(raspuns(stop_reason=s), C.CONSILIER, 1.0)["stop_reason"], s)

    def test_rezerva_acopera_costul(self):
        """Rezerva = (caracterele cererii / 2) la intrare + toata limita de iesire. In Q58, pe 2.392 de apeluri
        Sonnet, au fost cel putin 2,2 caractere pe token; deci costul real nu depaseste rezerva."""
        import plan as PL
        c = C.incarca_cazuri("principal")["W01"]
        corp = api.cerere(C.CONSILIER, "sys", [{"role": "user", "content": PL.text_cerere(c, "BRGN")}])
        car = len(json.dumps({"system": corp["system"], "messages": corp["messages"]}, ensure_ascii=False))
        real_maxim = api.cost_apel(C.CONSILIER, {"input_tokens": int(car / 2.2) + 1,
                                                 "output_tokens": corp["max_tokens"]})
        self.assertGreaterEqual(api.rezerva_apel(corp), real_maxim)

    def test_registru_campuri_cache_si_batch(self):
        with FolderTemporar():
            reg = api.Registru("pilot", "S1")
            cl = api.Client(CHEIE, reg, SIM.Transport("corect"), somn=lambda s: None)
            corp_ok = lambda corp, ant: SIM.raspuns_ok(corp, '{"cause": "C1", "advice": "x"}')  # noqa: E731
            cl.transport = corp_ok
            cl.apel(C.CONSILIER, "sys", [{"role": "user", "content": "x"}], "r1")
            linii = C.citeste_jsonl(C.cale_apeluri_api())
            primit = [x for x in linii if x["tip"] == "primit"][0]
            for k in ("cache_read_input_tokens", "cache_creation_input_tokens", "batch", "tokeni_intrare"):
                self.assertIn(k, primit)
            self.assertEqual(primit["batch"], "nu")
            self.assertAlmostEqual(reg.total(), api.sold("pilot")["total"], places=6)

    def test_cheia_nu_apare_in_jurnal(self):
        with FolderTemporar():
            reg = api.Registru("pilot", "S1")
            cl = api.Client(CHEIE, reg, lambda corp, ant: (500, f"eroare {CHEIE}"), somn=lambda s: None)
            with self.assertRaises(api.EroareInfrastructura):
                cl.apel(C.CONSILIER, "sys", [{"role": "user", "content": "x"}], "r1")
            self.assertNotIn(CHEIE, C.cale_apeluri_api().read_text(encoding="utf-8"))

    def test_garda_plafon(self):
        with FolderTemporar():
            reg = api.Registru("pilot", "S1")

            def garda(rez):
                if reg.total() + rez > 0.001:
                    raise api.EroarePlafon("x")
            cl = api.Client(CHEIE, reg, SIM.Transport("corect"), somn=lambda s: None, garda=garda)
            with self.assertRaises(api.EroarePlafon):
                cl.apel(C.CONSILIER, "sys", [{"role": "user", "content": "x"}], "r1")
            self.assertEqual(C.citeste_jsonl(C.cale_apeluri_api()), [])     # nimic trimis


if __name__ == "__main__":
    unittest.main()


class TestTransport(unittest.TestCase):
    def test_reincercari_5xx_si_erori_de_transport(self):
        import http.client
        with FolderTemporar():
            for cod in (429, 500, 501, 529, 599):
                apeluri = []

                def t(corp, ant, cod=cod):
                    apeluri.append(1)
                    return (cod, "{}") if len(apeluri) < 3 else SIM.Transport("corect")(corp, ant)
                reg = api.Registru("pilot", "S1")
                cl = api.Client(CHEIE, reg, t, somn=lambda s: None)
                with self.assertRaises(Exception):          # mesaj fara incident: simularea nu-l poate citi
                    cl.apel(C.CONSILIER, "sys", [{"role": "user", "content": "x"}], f"r{cod}")
                self.assertEqual(len(apeluri), 3, cod)       # a reincercat

            def rupt(corp, ant):
                raise OSError(f"transport HTTP: {http.client.IncompleteRead(b'')!r}")
            cl = api.Client(CHEIE, api.Registru("pilot", "S1"), rupt, somn=lambda s: None)
            with self.assertRaises(api.EroareInfrastructura):
                cl.apel(C.CONSILIER, "sys", [{"role": "user", "content": "x"}], "rupt")
