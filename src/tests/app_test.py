import unittest

from app import create_app


class TestVarastosovellus(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def luo_varasto(self, nimi="Mehu", tilavuus="100"):
        return self.client.post(
            "/varastot",
            data={"nimi": nimi, "tilavuus": tilavuus},
            follow_redirects=True,
        )

    def muuta_saldoa(self, nimi, maara, toiminto):
        return self.client.post(
            f"/varastot/{nimi}/{toiminto}",
            data={"maara": maara},
            follow_redirects=True,
        )

    def sisalto(self, vastaus):
        return vastaus.get_data(as_text=True)

    def test_etusivu_ilman_varastoja(self):
        vastaus = self.client.get("/")
        self.assertEqual(vastaus.status_code, 200)
        self.assertIn("Ei varastoja", self.sisalto(vastaus))

    def test_varaston_luonti_nayttaa_saldon_ja_tilan(self):
        vastaus = self.luo_varasto("Mehu", "100")
        sisalto = self.sisalto(vastaus)
        self.assertIn("Mehu", sisalto)
        self.assertIn("100.0", sisalto)
        self.assertNotIn("Ei varastoja", sisalto)

    def test_desimaalitilavuus_kelpaa(self):
        vastaus = self.luo_varasto("Olut", "20.5")
        self.assertIn("20.5", self.sisalto(vastaus))

    def test_tyhja_nimi_ei_luo_varastoa(self):
        vastaus = self.luo_varasto("   ", "100")
        self.assertIn("Nimi ei saa olla tyhjä.", self.sisalto(vastaus))
        self.assertIn("Ei varastoja", self.sisalto(vastaus))

    def test_ei_numeerinen_tilavuus_ei_luo_varastoa(self):
        vastaus = self.luo_varasto("Mehu", "sata")
        self.assertIn("Tilavuus pitää antaa lukuna.", self.sisalto(vastaus))
        self.assertIn("Ei varastoja", self.sisalto(vastaus))

    def test_negatiivinen_tilavuus_ei_luo_varastoa(self):
        vastaus = self.luo_varasto("Mehu", "-10")
        self.assertIn(
            "Tilavuus ei saa olla negatiivinen.", self.sisalto(vastaus)
        )
        self.assertIn("Ei varastoja", self.sisalto(vastaus))

    def test_samanniminen_varasto_ei_onnistu(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.luo_varasto("Mehu", "50")
        self.assertIn("on jo olemassa", self.sisalto(vastaus))

    def test_tavaran_lisaaminen_kasvattaa_saldoa(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.muuta_saldoa("Mehu", "50.5", "lisaa")
        self.assertIn("50.5", self.sisalto(vastaus))

    def test_lisays_tayttaa_varaston(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.muuta_saldoa("Mehu", "500", "lisaa")
        self.assertIn("100.0", self.sisalto(vastaus))
        self.assertIn("0.0", self.sisalto(vastaus))

    def test_negatiivinen_lisays_ei_muuta_saldoa(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.muuta_saldoa("Mehu", "-5", "lisaa")
        self.assertIn("Määrä ei saa olla negatiivinen.", self.sisalto(vastaus))
        self.assertIn(">0<", self.sisalto(vastaus))

    def test_ei_numeerinen_maara_ei_muuta_saldoa(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.muuta_saldoa("Mehu", "paljon", "lisaa")
        self.assertIn("Määrä pitää antaa lukuna.", self.sisalto(vastaus))

    def test_tavaran_ottaminen_pienentaa_saldoa(self):
        self.luo_varasto("Mehu", "100")
        self.muuta_saldoa("Mehu", "10", "lisaa")
        vastaus = self.muuta_saldoa("Mehu", "4", "ota")
        self.assertIn(">6.0<", self.sisalto(vastaus))

    def test_otto_tyhjentaa_varaston(self):
        self.luo_varasto("Mehu", "100")
        self.muuta_saldoa("Mehu", "10", "lisaa")
        vastaus = self.muuta_saldoa("Mehu", "50", "ota")
        self.assertIn(">0.0<", self.sisalto(vastaus))

    def test_negatiivinen_otto_ei_muuta_saldoa(self):
        self.luo_varasto("Mehu", "100")
        self.muuta_saldoa("Mehu", "10", "lisaa")
        vastaus = self.muuta_saldoa("Mehu", "-3", "ota")
        self.assertIn("Määrä ei saa olla negatiivinen.", self.sisalto(vastaus))
        self.assertIn(">10.0<", self.sisalto(vastaus))

    def test_tuntematon_varasto_antaa_virheilmoituksen(self):
        vastaus = self.muuta_saldoa("Olematon", "1", "lisaa")
        self.assertIn("Varastoa Olematon ei ole", self.sisalto(vastaus))

    def test_tuntematon_varasto_ei_voi_ottaa(self):
        vastaus = self.muuta_saldoa("Olematon", "1", "ota")
        self.assertIn("Varastoa Olematon ei ole", self.sisalto(vastaus))

    def test_aatelinen_tilavuus_ei_luo_varastoa(self):
        vastaus = self.luo_varasto("Mehu", "nan")
        self.assertIn("Tilavuus pitää antaa lukuna.", self.sisalto(vastaus))
        self.assertIn("Ei varastoja", self.sisalto(vastaus))

    def test_aatelinen_maara_ei_muuta_saldoa(self):
        self.luo_varasto("Mehu", "100")
        vastaus = self.muuta_saldoa("Mehu", "inf", "lisaa")
        self.assertIn("Määrä pitää antaa lukuna.", self.sisalto(vastaus))
        self.assertIn(">0<", self.sisalto(vastaus))
