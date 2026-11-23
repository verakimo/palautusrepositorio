import unittest
from ostoskori import Ostoskori
from tuote import Tuote

class TestOstoskori(unittest.TestCase):
    def setUp(self):
        self.kori = Ostoskori()

    def test_ostoskorin_hinta_ja_tavaroiden_maara_alussa(self):
        self.assertEqual(self.kori.hinta(), 0)

    def test_ostoskorin_tavaroiden_maara_alussa(self):
        self.assertEqual(self.kori.tavaroita_korissa(), 0)

    def test_yhden_tuotteen_lisaamisen_jalkeen_korissa_yksi_tavara(self):
        maito = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito)
        self.assertEqual(self.kori.tavaroita_korissa(), 1)

    def test_yhden_tuotteen_lisaamisen_jalkeen_korin_hinta_on_sama_kuin_tuotteen_hinta(self):
        maito = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito)
        self.assertEqual(self.kori.hinta(), 3)

    def test_kahden_eri_tuotteen_lisaamisen_jalkeen_korissa_kaksi_tavaraa(self):
        maito = Tuote("Maito", 3)
        mehu = Tuote("Mehu", 2)
        self.kori.lisaa_tuote(maito)
        self.kori.lisaa_tuote(mehu)
        self.assertEqual(self.kori.tavaroita_korissa(), 2)

    def test_kahden_eri_tuotteen_lisaamisen_jalkeen_korin_hinnta_on_sama_kuin_tuotteiden_hintojen_summa(self):
        maito = Tuote("Maito", 3)
        mehu = Tuote("Mehu", 2)
        self.kori.lisaa_tuote(maito)
        self.kori.lisaa_tuote(mehu)
        self.assertEqual(self.kori.hinta(), 5)

    def test_kahden_saman_tuotteen_lisaamisen_jalkeen_korissa_kaksi_tavaraa(self):
        maito1 = Tuote("Maito", 3)
        maito2 = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito1)
        self.kori.lisaa_tuote(maito2)
        self.assertEqual(self.kori.tavaroita_korissa(), 2)

    def test_kahden_saman_tuotteen_lisaamisen_jalkeen_korin_hinta_on_sama_kuin_kaksi_kertaa_tuotteen_hinta(self):
        maito1 = Tuote("Maito", 3)
        maito2 = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito1)
        self.kori.lisaa_tuote(maito2)
        self.assertEqual(self.kori.hinta(), 6)

    def test_yhden_tuotteen_lisaamisen_jalkeen_ostokset_palauttaa_yhden_ostoksen(self):
        maito = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito)
        self.assertEqual(len(self.kori.ostokset()), 1)

    def test_yhden_tuotteen_lisaamisen_jalkeen_ostoksen_lukumaara_on_yksi(self):
        maito = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito)
        ostokset = self.kori.ostokset()
        self.assertEqual(ostokset[0].lukumaara(), 1)

    def test_kahden_eri_tuotteen_lisaamisen_jalkeen_ostoksia_on_kaksi(self):
        maito = Tuote("Maito", 3)
        mehu = Tuote("Mehu", 2)
        self.kori.lisaa_tuote(maito)
        self.kori.lisaa_tuote(mehu)
        self.assertEqual(len(self.kori.ostokset()), 2)

    def test_kahden_saman_tuotteen_lisaamisen_jalkeen_ostoksia_on_yksi_lukumaara_kaksi(self):
        maito1 = Tuote("Maito", 3)
        maito2 = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito1)
        self.kori.lisaa_tuote(maito2)
        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 1)
        self.assertEqual(ostokset[0].lukumaara(), 2)

    def test_kahden_saman_tuotteen_lisaamisen_jalkeen_ostos_nimee_tuotteen_oikein(self):
        maito1 = Tuote("Maito", 3)
        maito2 = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito1)
        self.kori.lisaa_tuote(maito2)
        ostos = self.kori.ostokset()[0]
        self.assertEqual(ostos.tuotteen_nimi(), "Maito")
        self.assertEqual(ostos.lukumaara(), 2)

    def test_kahden_saman_tuotteen_jalkeen_yhden_poistamisen_jalkeen_ostos_on_yksi(self):
        maito1 = Tuote("Maito", 3)
        maito2 = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito1)
        self.kori.lisaa_tuote(maito2)
        self.kori.poista_tuote(maito1)
        ostokset = self.kori.ostokset()
        self.assertEqual(len(ostokset), 1)
        self.assertEqual(ostokset[0].lukumaara(), 1)

    def test_jos_yksi_tuote_lisatty_ja_poistettu_kori_tyhja(self):
        maito = Tuote("Maito", 3)
        self.kori.lisaa_tuote(maito)
        self.kori.poista_tuote(maito)
        self.assertEqual(len(self.kori.ostokset()), 0)
        self.assertEqual(self.kori.tavaroita_korissa(), 0)
        self.assertEqual(self.kori.hinta(), 0)

    def test_tyhjennys_tyhjentaa_korin(self):
        maito = Tuote("Maito", 3)
        mehu = Tuote("Mehu", 2)
        self.kori.lisaa_tuote(maito)
        self.kori.lisaa_tuote(mehu)
        self.kori.tyhjenna()
        self.assertEqual(len(self.kori.ostokset()), 0)
        self.assertEqual(self.kori.tavaroita_korissa(), 0)
        self.assertEqual(self.kori.hinta(), 0)
