from tuomari import Tuomari


class KiviPaperiSakset:
    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Aliluokan tulee toteuttaa toisen pelaajan siirto")

    def anna_tietokoneen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError("Pelimuodon tulee toteuttaa tietokoneen siirto")

    def _tietokoneen_siirto(self, tekoaly, tulosta=True):
        siirto = tekoaly.anna_siirto()
        if tulosta:
            print(f"Tietokone valitsi: {siirto}")
        return siirto

    def onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")

    def _onko_ok_siirto(self, siirto):
        return self.onko_ok_siirto(siirto)