from varasto import Varasto


class Varastot:
    """Muistissa pidettävä kokoelma nimettyjä varastoja."""

    def __init__(self):
        self._varastot = {}

    def luo(self, nimi, tilavuus):
        if not nimi:
            raise ValueError("Nimi ei saa olla tyhjä")
        if nimi in self._varastot:
            raise ValueError(f"Varasto {nimi} on jo olemassa")
        self._varastot[nimi] = Varasto(tilavuus)

    def kaikki(self):
        return list(self._varastot.items())

    def hae(self, nimi):
        if nimi not in self._varastot:
            raise ValueError(f"Varastoa {nimi} ei ole")
        return self._varastot[nimi]
