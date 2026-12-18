"""Web-pelin keskeisten käyttäjäpolkujen testit."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from web import create_app


class WebPeliTest(unittest.TestCase):
    def setUp(self):
        self.app = create_app({"TESTING": True, "SECRET_KEY": "test-secret"})
        self.client = self.app.test_client()

    def aloita(self, pelimuoto):
        return self.client.post("/uusi-peli", data={"pelimuoto": pelimuoto}, follow_redirects=True)

    def tee_siirto(self, siirto):
        return self.client.post("/siirto", data={"siirto": siirto}, follow_redirects=True)

    def pelaa_pvp_kierros(self, eka, toka):
        self.tee_siirto(eka)
        return self.tee_siirto(toka)

    def test_ai_pelaa_kierroksen_ja_pisteet_paivittyvat(self):
        vastaus = self.aloita("b")
        self.assertIn(b"Valitse siirtosi", vastaus.data)

        vastaus = self.tee_siirto("k")

        self.assertIn(b"Kierros pelattu", vastaus.data)
        self.assertIn(b"Tietokone", vastaus.data)
        self.assertEqual(len(self.app.extensions["pelit"]), 1)

    def test_parannettu_ai_saa_pelaajan_siirron_muistiin(self):
        self.aloita("c")
        tila = next(iter(self.app.extensions["pelit"].values()))
        tekoaly = tila["peli"].tekoaly
        with patch.object(tekoaly, "aseta_siirto", wraps=tekoaly.aseta_siirto) as aseta_siirto:
            self.tee_siirto("s")

        aseta_siirto.assert_called_once_with("s")

    def test_pvp_piilottaa_ensimmaisen_siirron_ja_pisteyttaa_kierroksen(self):
        vastaus = self.aloita("a")
        self.assertIn("Pelaaja vastaan pelaaja".encode(), vastaus.data)

        vastaus = self.tee_siirto("k")
        self.assertIn("Siirtoa ei näytetä".encode(), vastaus.data)

        vastaus = self.tee_siirto("s")
        tila = next(iter(self.app.extensions["pelit"].values()))
        self.assertEqual(tila["tuomari"].ekan_pisteet, 1)
        self.assertIn(b"Pelaaja 1 voitti", vastaus.data)

    def test_peli_paattyy_tuloksessa_kolme_nolla(self):
        self.aloita("a")

        for _ in range(3):
            vastaus = self.pelaa_pvp_kierros("k", "s")

        tila = next(iter(self.app.extensions["pelit"].values()))
        self.assertTrue(tila["peli"].peli_paattynyt())
        self.assertEqual(tila["peli"].voittaja(), "Pelaaja 1")
        self.assertIn("Pelaaja 1 voitti pelin!".encode(), vastaus.data)
        self.assertIn("Aloita uusi peli".encode(), vastaus.data)
        self.assertNotIn(b"move-grid", vastaus.data)

        self.tee_siirto("k")
        self.assertEqual(tila["tuomari"].ekan_pisteet, 3)

    def test_tuloksessa_kolme_kaksi_peli_jatkuu_ja_nelja_kaksi_paattaa(self):
        self.aloita("a")
        kierrokset = [("k", "s"), ("s", "k"), ("k", "s"), ("s", "k"), ("k", "s")]
        for eka, toka in kierrokset:
            vastaus = self.pelaa_pvp_kierros(eka, toka)

        tila = next(iter(self.app.extensions["pelit"].values()))
        self.assertEqual((tila["tuomari"].ekan_pisteet, tila["tuomari"].tokan_pisteet), (3, 2))
        self.assertFalse(tila["peli"].peli_paattynyt())
        self.assertIn(b"Valitse seuraava siirto", vastaus.data)

        vastaus = self.pelaa_pvp_kierros("k", "s")
        self.assertTrue(tila["peli"].peli_paattynyt())
        self.assertEqual(tila["peli"].voittaja(), "Pelaaja 1")
        self.assertIn("Pelaaja 1 voitti pelin!".encode(), vastaus.data)

    def test_webista_voi_aloittaa_uuden_pelin_paattyneen_pelin_jalkeen(self):
        self.aloita("a")
        for _ in range(3):
            self.tee_siirto("k")
            self.tee_siirto("s")

        vastaus = self.client.post("/lopeta", follow_redirects=True)

        self.assertIn("Valitse vastustaja".encode(), vastaus.data)
        self.assertEqual(len(self.app.extensions["pelit"]), 0)

    def test_salaisen_avaimen_puuttuessa_luodaan_satunnainen_avain_ja_varoitetaan(self):
        tuloste = StringIO()
        with patch.dict("os.environ", {}, clear=True):
            with patch("web.secrets.token_hex", return_value="satunnainen-avain") as token_hex:
                with redirect_stdout(tuloste):
                    app = create_app({"TESTING": True})

        token_hex.assert_called_once_with()
        self.assertEqual(app.secret_key, "satunnainen-avain")
        self.assertIn("FLASK_SECRET_KEY ei ole asetettu", tuloste.getvalue())
        self.assertIn("Istunnot nollautuvat", tuloste.getvalue())


if __name__ == "__main__":
    unittest.main()
