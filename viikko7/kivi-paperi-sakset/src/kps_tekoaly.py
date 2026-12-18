from kps import KiviPaperiSakset


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self, tekoaly):
        super().__init__()
        self.tekoaly = tekoaly

    def _pelaaja2_siirto(self, ekan_siirto):
        tokan_siirto = self.tekoaly.anna_siirto()

        print(f"Tietokone valitsi: {tokan_siirto}")

        self.tekoaly.aseta_siirto(ekan_siirto)

        return tokan_siirto
