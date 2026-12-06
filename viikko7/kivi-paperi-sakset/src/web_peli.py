from kps_peli_tehdas import luo_peli
from tuomari import Tuomari


PELIMUODOT = {
    "a": "Kaksinpeli",
    "b": "Tekoäly",
    "c": "Parannettu tekoäly",
}

SIIRTO_NIMET = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}


class WebPeli:
    def __init__(self, pelimuoto):
        if pelimuoto not in PELIMUODOT:
            raise ValueError("Tuntematon pelimuoto")

        self.pelimuoto = pelimuoto
        self.peli = luo_peli(pelimuoto)
        self.tuomari = Tuomari()
        self.ekan_voittosiirrot = []
        self.tokan_voittosiirrot = []
        self.siirto_odottaa = None
        self.viimeisin_kierros = None
        self.kierroksia = 0
        self.ottelu_loppunut = False

    @property
    def pelaaja_kaksi(self):
        if self.pelimuoto == "a":
            return "Toinen pelaaja"
        return "Tietokone"

    @property
    def ottelun_voittaja(self):
        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet

        if ekan_pisteet >= 3 and ekan_pisteet - tokan_pisteet >= 2:
            return "Sinä"
        if tokan_pisteet >= 3 and tokan_pisteet - ekan_pisteet >= 2:
            return self.pelaaja_kaksi
        return None

    @property
    def mestarititteli(self):
        voittaja = self.ottelun_voittaja
        if not self.ottelu_loppunut or voittaja is None:
            return None

        if voittaja == "Sinä":
            voittosiirrot = self.ekan_voittosiirrot
        else:
            voittosiirrot = self.tokan_voittosiirrot

        if not voittosiirrot or len(set(voittosiirrot)) != 1:
            return None

        return {
            "k": "Kiven Mestari!",
            "p": "Paperin Mestari!",
            "s": "Saksien Mestari!",
        }[voittosiirrot[0]]

    def aloita_kierros(self, ekan_siirto):
        self._varmista_kierros_kaynnissa()
        self._validoi_siirto(ekan_siirto)

        if self.pelimuoto == "a":
            self.siirto_odottaa = ekan_siirto
            return None

        tokan_siirto = self.peli.anna_tietokoneen_siirto(ekan_siirto)
        return self._kirjaa_kierros(ekan_siirto, tokan_siirto)

    def viimeistele_kierros(self, tokan_siirto):
        self._varmista_kierros_kaynnissa()
        if self.siirto_odottaa is None:
            raise ValueError("Ensimmäisen pelaajan siirto puuttuu")

        self._validoi_siirto(tokan_siirto)
        ekan_siirto = self.siirto_odottaa
        self.siirto_odottaa = None
        return self._kirjaa_kierros(ekan_siirto, tokan_siirto)

    def _varmista_kierros_kaynnissa(self):
        if self.ottelu_loppunut:
            raise ValueError("Ottelu on päättynyt")

    def _validoi_siirto(self, siirto):
        if not self.peli._onko_ok_siirto(siirto):
            raise ValueError("Valitse kivi, paperi tai sakset")

    def _kirjaa_kierros(self, ekan_siirto, tokan_siirto):
        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet
        self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self.kierroksia += 1

        if self.tuomari.ekan_pisteet > ekan_pisteet:
            self.ekan_voittosiirrot.append(ekan_siirto)
        elif self.tuomari.tokan_pisteet > tokan_pisteet:
            self.tokan_voittosiirrot.append(tokan_siirto)

        if self.tuomari.tasapelit > 0 and ekan_siirto == tokan_siirto:
            tulos = "Tasapeli"
        elif self.tuomari.ekan_pisteet > ekan_pisteet:
            tulos = "Sinä voitat kierroksen"
        else:
            tulos = f"{self.pelaaja_kaksi} voittaa kierroksen"

        self.ottelu_loppunut = (
            max(
                self.tuomari.ekan_pisteet,
                self.tuomari.tokan_pisteet,
            ) >= 3 and
            abs(self.tuomari.ekan_pisteet - self.tuomari.tokan_pisteet) >= 2)
        self.viimeisin_kierros = {
            "ekan_siirto": ekan_siirto,
            "tokan_siirto": tokan_siirto,
            "tulos": tulos,
        }
        return self.viimeisin_kierros