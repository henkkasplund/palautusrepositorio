from tuomari import Tuomari


class KiviPaperiSakset:
    VOITTOON_TARVITTAVAT_PISTEET = 3
    TARVITTAVA_JOHTO = 2

    def __init__(self):
        self.tuomari = Tuomari()

    def pelaa(self):
        self.tuomari = Tuomari()

        while not self.peli_paattynyt():
            _, _, kelvollinen = self.pelaa_kierros()
            if not kelvollinen:
                break
            print(self.tuomari)

        print("Kiitos!")
        print(self.tuomari)
        if self.voittaja():
            print(f"{self.voittaja()} voitti pelin!")

    def pelaa_kierros(self, ekan_siirto=None, tokan_siirto=None):
        if self.peli_paattynyt():
            return None, None, False

        if ekan_siirto is None:
            ekan_siirto = self._pelaaja1_siirto()

        if tokan_siirto is None:
            tokan_siirto = self._pelaaja2_siirto(ekan_siirto)

        kelvollinen = self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto)
        if kelvollinen:
            self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)

        return ekan_siirto, tokan_siirto, kelvollinen


    def voittaja(self):
        ekan = self.tuomari.ekan_pisteet
        tokan = self.tuomari.tokan_pisteet

        if ekan >= self.VOITTOON_TARVITTAVAT_PISTEET and ekan - tokan >= self.TARVITTAVA_JOHTO:
            return "Pelaaja 1"
        if tokan >= self.VOITTOON_TARVITTAVAT_PISTEET and tokan - ekan >= self.TARVITTAVA_JOHTO:
            return "Pelaaja 2"
        return None

    def peli_paattynyt(self):
        return self.voittaja() is not None

    def _pelaaja1_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _pelaaja2_siirto(self, _ekan_siirto):
        raise NotImplementedError("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
