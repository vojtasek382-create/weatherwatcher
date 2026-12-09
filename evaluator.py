from models import DataPocasi, PravidloAktivity


class VyhodnocovacAktivit:
    def __init__(self) -> None:
        self.pravidla: list[PravidloAktivity] = [
            PravidloAktivity(
                nazev="Běh",
                min_teplota=5.0,
                max_teplota=22.0,
                max_rychlost_vetru=8.0,
                povolit_dest=False,
            ),
            PravidloAktivity(
                nazev="Horská turistika",
                min_teplota=8.0,
                max_teplota=25.0,
                max_rychlost_vetru=10.0,
                povolit_dest=False,
            ),
            PravidloAktivity(
                nazev="Procházka",
                min_teplota=0.0,
                max_teplota=30.0,
                max_rychlost_vetru=12.0,
                povolit_dest=True,
            ),
            PravidloAktivity(
                nazev="Jízda na kole",
                min_teplota=12.0,
                max_teplota=28.0,
                max_rychlost_vetru=7.0,
                povolit_dest=False,
            ),
        ]

    def vyhodnot(self, pocasi: DataPocasi) -> list[str]:
        vhodne_aktivity: list[str] = []
        for pravidlo in self.pravidla:
            if pravidlo.je_vhodne(pocasi):
                vhodne_aktivity.append(pravidlo.nazev)
        return vhodne_aktivity
