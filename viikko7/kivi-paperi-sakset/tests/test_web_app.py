import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from web_app import app, pelit


class WebAppTest(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()
        pelit.clear()

    def tearDown(self):
        pelit.clear()

    def test_hot_seat_vaihtaa_pelaajaa_nayttamatta_siirtoa(self):
        self.client.post("/uusi-ottelu", data={"pelimuoto": "a"})

        self.client.post("/siirto", data={"siirto": "k"})
        vaihtonakyma = self.client.get("/").get_data(as_text=True)

        self.assertIn("Pelaaja 2, valitse siirtosi.", vaihtonakyma)
        self.assertNotIn("VIIME KIERROS", vaihtonakyma)

        self.client.post("/siirto", data={"siirto": "s"})
        tulosnakyma = self.client.get("/").get_data(as_text=True)

        self.assertIn("Sinä voitat kierroksen", tulosnakyma)
        self.assertIn("VIIME KIERROS", tulosnakyma)

    def test_tekoalypeli_nayttaa_kierrostuloksen(self):
        self.client.post("/uusi-ottelu", data={"pelimuoto": "b"})

        self.client.post("/siirto", data={"siirto": "s"})
        sivu = self.client.get("/").get_data(as_text=True)

        self.assertIn("VIIME KIERROS", sivu)
        self.assertIn("Tietokone", sivu)

    def test_tuntematon_pelimuoto_hylataan(self):
        vastaus = self.client.post("/uusi-ottelu", data={"pelimuoto": "x"})

        self.assertEqual(vastaus.status_code, 400)


if __name__ == "__main__":
    unittest.main()