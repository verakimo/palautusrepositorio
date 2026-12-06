import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from kps_peli_tehdas import luo_peli
from tekoaly_parannettu import TekoalyParannettu
from web_peli import WebPeli


class WebPeliTest(unittest.TestCase):
    def test_kaksinpeli_odottaa_toista_siirtoa(self):
        peli = WebPeli("a")

        self.assertIsNone(peli.aloita_kierros("k"))
        self.assertEqual(peli.tuomari.ekan_pisteet, 0)
        self.assertEqual(peli.viimeistele_kierros("s")["tulos"], "Sinä voitat kierroksen")
        self.assertEqual(peli.tuomari.ekan_pisteet, 1)

    def test_tasapeli_kirjataan_tuomarilla(self):
        peli = WebPeli("a")
        peli.aloita_kierros("p")

        kierros = peli.viimeistele_kierros("p")

        self.assertEqual(kierros["tulos"], "Tasapeli")
        self.assertEqual(peli.tuomari.tasapelit, 1)
        self.assertEqual(peli.tuomari.ekan_pisteet, 0)
        self.assertEqual(peli.tuomari.tokan_pisteet, 0)

    def test_molemmat_tekoalyt_tuottavat_siirron(self):
        for pelimuoto in ("b", "c"):
            with self.subTest(pelimuoto=pelimuoto):
                peli = WebPeli(pelimuoto)

                kierros = peli.aloita_kierros("p")

                self.assertIn(kierros["tokan_siirto"], ("k", "p", "s"))
                self.assertEqual(peli.kierroksia, 1)

    def test_parannettu_tekoaly_sailyttaa_siirtohistorian(self):
        peli = WebPeli("c")

        peli.aloita_kierros("p")
        peli.aloita_kierros("s")

        self.assertEqual(peli.peli._tekoaly._muisti[:2], ["p", "s"])

    def test_parannettu_tekoaly_valitsee_suurimman_siirtomaaran(self):
        tekoaly = TekoalyParannettu(10)
        for siirto in ("k", "s", "k", "s", "k", "k"):
            tekoaly.aseta_siirto(siirto)

        self.assertEqual(tekoaly.anna_siirto(), "k")

    def test_tehdas_hylkaa_muut_kuin_tasmalliset_valinnat(self):
        self.assertIsNone(luo_peli("lopeta"))
        self.assertIsNotNone(luo_peli("a"))

    def test_ottelu_paattyy_kolmen_voiton_ja_kahden_johdon_jalkeen(self):
        peli = WebPeli("a")
        kierrokset = (("k", "p"), ("k", "s"), ("k", "s"), ("k", "s"))

        for ekan_siirto, tokan_siirto in kierrokset:
            peli.aloita_kierros(ekan_siirto)
            peli.viimeistele_kierros(tokan_siirto)

        self.assertTrue(peli.ottelu_loppunut)
        self.assertEqual(peli.ottelun_voittaja, "Sinä")
        self.assertEqual(peli.tuomari.ekan_pisteet, 3)
        self.assertEqual(peli.tuomari.tokan_pisteet, 1)
        with self.assertRaises(ValueError):
            peli.aloita_kierros("k")

    def test_kaksi_voittoa_johdolla_ei_paateta_ottelua(self):
        peli = WebPeli("a")

        for _ in range(2):
            peli.aloita_kierros("p")
            peli.viimeistele_kierros("k")

        self.assertEqual(peli.tuomari.ekan_pisteet, 2)
        self.assertEqual(peli.tuomari.tokan_pisteet, 0)
        self.assertFalse(peli.ottelu_loppunut)

    def test_kolme_voittoa_yhden_johdolla_ei_paateta_ottelua(self):
        peli = WebPeli("a")
        kierrokset = (("p", "k"), ("k", "p"), ("k", "s"), ("k", "p"), ("p", "k"))

        for ekan_siirto, tokan_siirto in kierrokset:
            peli.aloita_kierros(ekan_siirto)
            peli.viimeistele_kierros(tokan_siirto)

        self.assertEqual(peli.tuomari.ekan_pisteet, 3)
        self.assertEqual(peli.tuomari.tokan_pisteet, 2)
        self.assertFalse(peli.ottelu_loppunut)

        peli.aloita_kierros("p")
        peli.viimeistele_kierros("k")

        self.assertEqual(peli.tuomari.ekan_pisteet, 4)
        self.assertEqual(peli.tuomari.tokan_pisteet, 2)
        self.assertTrue(peli.ottelu_loppunut)

    def test_mestarititteli_annetaan_yhdenmukaisista_voittosiirroista(self):
        siirrot = {
            "k": ("s", "Kiven Mestari!"),
            "p": ("k", "Paperin Mestari!"),
            "s": ("p", "Saksien Mestari!"),
        }

        for siirto, (vastustajan_siirto, titteli) in siirrot.items():
            with self.subTest(siirto=siirto):
                peli = WebPeli("a")

                for _ in range(3):
                    peli.aloita_kierros(siirto)
                    if not peli.ottelu_loppunut:
                        self.assertIsNone(peli.mestarititteli)
                        peli.viimeistele_kierros(vastustajan_siirto)

                self.assertEqual(peli.mestarititteli, titteli)

    def test_sekavat_voittosiirrot_eivat_anna_mestaritittelia(self):
        peli = WebPeli("a")
        kierrokset = (("k", "s"), ("p", "k"), ("s", "p"))

        for ekan_siirto, tokan_siirto in kierrokset:
            peli.aloita_kierros(ekan_siirto)
            peli.viimeistele_kierros(tokan_siirto)

        self.assertTrue(peli.ottelu_loppunut)
        self.assertIsNone(peli.mestarititteli)

    def test_tappiot_ja_tasapelit_eivat_vaikuta_mestarititteliin(self):
        peli = WebPeli("a")
        kierrokset = [("p", "s"), ("s", "s")] + [("k", "s")] * 3

        for ekan_siirto, tokan_siirto in kierrokset:
            peli.aloita_kierros(ekan_siirto)
            if not peli.ottelu_loppunut:
                peli.viimeistele_kierros(tokan_siirto)

        self.assertEqual(peli.tuomari.tokan_pisteet, 1)
        self.assertEqual(peli.tuomari.tasapelit, 1)
        self.assertEqual(peli.mestarititteli, "Kiven Mestari!")

    def test_mestarititteli_perustuu_toisen_pelaajan_voittosiirtoihin(self):
        peli = WebPeli("a")
        kierrokset = (("k", "s"), ("k", "p"), ("k", "p"), ("k", "p"))

        for ekan_siirto, tokan_siirto in kierrokset:
            peli.aloita_kierros(ekan_siirto)
            peli.viimeistele_kierros(tokan_siirto)

        self.assertEqual(peli.ottelun_voittaja, "Toinen pelaaja")
        self.assertEqual(peli.mestarititteli, "Paperin Mestari!")

    def test_virheelliset_pelimuodot_ja_siirrot_hylataan(self):
        with self.assertRaises(ValueError):
            WebPeli("x")

        peli = WebPeli("a")
        with self.assertRaises(ValueError):
            peli.aloita_kierros("x")


if __name__ == "__main__":
    unittest.main()