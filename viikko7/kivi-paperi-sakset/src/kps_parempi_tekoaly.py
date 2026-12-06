from kps_peli import KiviPaperiSakset
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly = TekoalyParannettu(10)

    def _toisen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tietokoneen_siirto(self._tekoaly)
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return tokan_siirto

    def anna_tietokoneen_siirto(self, ensimmaisen_siirto):
        tokan_siirto = self._tietokoneen_siirto(self._tekoaly, tulosta=False)
        self._tekoaly.aseta_siirto(ensimmaisen_siirto)
        return tokan_siirto
