import unittest

from varastot import Varastot


class TestVarastot(unittest.TestCase):
    def setUp(self):
        self.varastot = Varastot()

    def test_luotu_varasto_loytyy_nimella(self):
        self.varastot.luo("Mehu", 100.0)
        varasto = self.varastot.hae("Mehu")
        self.assertEqual(varasto.tilavuus, 100.0)
        self.assertEqual(len(self.varastot.kaikki()), 1)

    def test_tyhja_nimi_hylataan(self):
        with self.assertRaises(ValueError):
            self.varastot.luo("", 100.0)

    def test_samanniminen_varasto_hylataan(self):
        self.varastot.luo("Mehu", 100.0)
        with self.assertRaises(ValueError):
            self.varastot.luo("Mehu", 50.0)

    def test_tuntematon_varasto_hylataan(self):
        with self.assertRaises(ValueError):
            self.varastot.hae("Olematon")
