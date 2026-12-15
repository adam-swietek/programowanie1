class Konto:
    def __init__(self, wlasciciel, saldo=0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    def wplac(self, kwota):
        if kwota > 0:
            self.saldo += kwota

    def wyplac(self, kwota):
        if kwota > 0 and kwota <= self.saldo:
            self.saldo -= kwota
            return True
        else:
            return False

a = Konto("Anna", 100.00)
a.wplac(50.00)
b = Konto("Piotr", 80.00)

print(f'{a.wlasciciel}: {a.saldo:.2f} zl')
print(f'{b.wlasciciel}: {b.saldo:.2f} zl')

print(f'Wyplata 200 zl z konta Anny: {a.wyplac(200.00)}')
print(f'Anna po próbie wyplaty: {a.saldo:.2f} zl')