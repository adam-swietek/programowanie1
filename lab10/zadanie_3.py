class Dziennik:
    def __init__(self, imie):
        self.imie = imie
        self.oceny = []

    def dodaj_ocene(self, ocena):
        self.oceny.append(ocena)

    def srednia(self):
        if self.oceny:
            return sum(self.oceny) / len(self.oceny)
        return None

a = Dziennik("Anna")
a.dodaj_ocene(4.0)
a.dodaj_ocene(5.0)
a.dodaj_ocene(3.0)
print(f'{a.imie}: {a.oceny}, srednia: {a.srednia()}')

b = Dziennik("Piotr")
b.dodaj_ocene(5.0)
b.dodaj_ocene(5.0)
print(f'{b.imie}: {b.oceny}, srednia: {b.srednia()}')