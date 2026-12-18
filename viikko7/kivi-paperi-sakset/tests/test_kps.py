"""Yhteisen kierros- ja pelin päättymislogiikan testit."""

import unittest

from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja


class KiviPaperiSaksetTest(unittest.TestCase):
    def test_peli_paattyy_viiteen_voittoon_eika_salli_lisakierrosta(self):
        peli = KPSPelaajaVsPelaaja()

        for _ in range(4):
            _, _, kelvollinen = peli.pelaa_kierros("k", "s")
            self.assertTrue(kelvollinen)
            self.assertFalse(peli.peli_paattynyt())

        _, _, kelvollinen = peli.pelaa_kierros("k", "s")
        self.assertTrue(kelvollinen)
        self.assertTrue(peli.peli_paattynyt())
        self.assertEqual(peli.voittaja(), "Pelaaja 1")

        siirrot = peli.pelaa_kierros("p", "k")
        self.assertEqual(siirrot, (None, None, False))
        self.assertEqual(peli.tuomari.ekan_pisteet, 5)


if __name__ == "__main__":
    unittest.main()
