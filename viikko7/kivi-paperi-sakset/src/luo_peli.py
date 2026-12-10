from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu


def luo_peli(vastaus):
    if vastaus.endswith("a"):
        return KPSPelaajaVsPelaaja()

    if vastaus.endswith("b"):
        return KPSTekoaly(Tekoaly())

    if vastaus.endswith("c"):
        return KPSTekoaly(TekoalyParannettu(10))

    return None
