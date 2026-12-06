from kps_peli import KiviPaperiSakset
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSakset):
    def __init__(self):
        self._tekoaly = Tekoaly()

    def _toisen_siirto(self, ensimmaisen_siirto):
        return self._tietokoneen_siirto(self._tekoaly)

    def anna_tietokoneen_siirto(self, ensimmaisen_siirto):
        return self._tietokoneen_siirto(self._tekoaly, tulosta=False)
