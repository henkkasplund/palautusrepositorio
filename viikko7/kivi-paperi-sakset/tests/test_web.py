"""Web-pelin keskeisten käyttäjäpolkujen testit."""

import unittest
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

    def test_salainen_avain_vaaditaan(self):
        with self.assertRaises(RuntimeError):
            create_app({"TESTING": True, "SECRET_KEY": None})


if __name__ == "__main__":
    unittest.main()
