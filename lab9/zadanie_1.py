class Produkt:
    def __init__(self, nazwa, cena, ilosc):
        self.nazwa = nazwa
        self.cena = cena
        self.ilosc = ilosc

    def wartosc(self):
        return self.cena * self.ilosc

a = Produkt("Mysz", 50, 5)
b = Produkt("Klawiatura", 120, 3)

print(f'{a.nazwa}: {a.wartosc():.2f} zl')
print(f'{b.nazwa}: {b.wartosc():.2f} zl')