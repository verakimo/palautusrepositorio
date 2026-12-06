import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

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

    def test_ottelu_paattyy_viiteen_voittoon(self):
        peli = WebPeli("b")
        peli.peli.anna_tietokoneen_siirto = lambda siirto: "s"

        for _ in range(5):
            peli.aloita_kierros("k")

        self.assertTrue(peli.ottelu_loppunut)
        self.assertEqual(peli.ottelun_voittaja, "Sinä")
        with self.assertRaises(ValueError):
            peli.aloita_kierros("k")

    def test_virheelliset_pelimuodot_ja_siirrot_hylataan(self):
        with self.assertRaises(ValueError):
            WebPeli("x")

        peli = WebPeli("a")
        with self.assertRaises(ValueError):
            peli.aloita_kierros("x")


if __name__ == "__main__":
    unittest.main()