"""Yhteisen kierros- ja pelin päättymislogiikan testit."""

import unittest

from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja


class KiviPaperiSaksetTest(unittest.TestCase):
    def setUp(self):
        self.peli = KPSPelaajaVsPelaaja()

    def aseta_pisteet(self, eka, toka):
        self.peli.tuomari.ekan_pisteet = eka
        self.peli.tuomari.tokan_pisteet = toka

    def test_peli_paattyy_tuloksessa_kolme_nolla(self):
        self.aseta_pisteet(3, 0)

        self.assertTrue(self.peli.peli_paattynyt())
        self.assertEqual(self.peli.voittaja(), "Pelaaja 1")

    def test_peli_jatkuu_tuloksessa_kolme_kaksi(self):
        self.aseta_pisteet(3, 2)

        self.assertFalse(self.peli.peli_paattynyt())
        self.assertIsNone(self.peli.voittaja())

    def test_peli_paattyy_tuloksessa_nelja_kaksi(self):
        self.aseta_pisteet(4, 2)

        self.assertTrue(self.peli.peli_paattynyt())
        self.assertEqual(self.peli.voittaja(), "Pelaaja 1")

    def test_tasapelit_eivat_vaikuta_pelin_paattymiseen(self):
        self.aseta_pisteet(1, 0)
        for _ in range(10):
            self.peli.pelaa_kierros("k", "k")
        self.assertFalse(self.peli.peli_paattynyt())

        self.aseta_pisteet(3, 2)
        for _ in range(10):
            self.peli.pelaa_kierros("k", "k")
        self.assertFalse(self.peli.peli_paattynyt())
        self.assertEqual(self.peli.tuomari.tasapelit, 20)

        self.aseta_pisteet(4, 2)
        self.assertTrue(self.peli.peli_paattynyt())

    def test_peli_paattyy_eika_salli_lisakierrosta(self):
        self.aseta_pisteet(4, 2)

        siirrot = self.peli.pelaa_kierros("p", "k")

        self.assertEqual(siirrot, (None, None, False))
        self.assertEqual(self.peli.tuomari.ekan_pisteet, 4)


if __name__ == "__main__":
    unittest.main()
