import matplotlib.pyplot as plt

def rysuj_wykresy(dane):
    # Wydatki wedlug kategorii

    x = dane.kategorie()[0]['kategoria']
    y = dane.kategorie()[0]['kwota']

    plt.bar(x, y)
    plt.title('Wydatki wedlug kategorii')
    plt.xlabel('Kategoria')
    plt.ylabel('Kwota [PLN]')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Wydatki w kolejnych miesiacach

    x = dane.miesiace()['miesiac']
    y = dane.miesiace()['kwota']

    plt.plot(x, y)
    plt.title('Wydatki w kolejnych miesiacach')
    plt.xlabel('Miesiąc')
    plt.ylabel('Kwota [PLN]')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()