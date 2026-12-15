from analiza import AnalizaWydatkow

MENU = '''========== MOJ BUDZET ==========
1. Podstawowe statystyki
2. Wydatki wedlug kategorii
3. Wydatki w kolejnych miesiacach
4. Filtruj transakcje
5. Najwieksze wydatki
6. Wykresy
0. Zakoncz
================================'''

def main():
    try:
        analiza = AnalizaWydatkow("wydatki_2026.csv")
    except FileNotFoundError:
        print("Nie znaleziono pliku z danymi.")
        return None

    print(analiza.opis())

    while True:
        print(MENU)

        choice = input('Wybierz opcje: ').strip()

        if choice == '0':
            print('Koniec programu')
            break
        elif choice == '1':
            print(analiza.statystyki())
        elif choice == '2':
            df_grouped, df_procent = analiza.kategorie()
            print(f'''
    Kategoria o najwiekszej łacznej sumie wydatków:
    {df_grouped.iloc[0]['kategoria']} - {df_grouped.iloc[0]['kwota']} PLN
    Procentowy udział kazdej kategorii w łącznych wydatkach:
    {df_procent}''')
        elif choice == '3':
            print(f'''
    Wydatki w kolejnych miesiacach:
    {analiza.miesiace()}
    Miesiąc o najwyższych wydatkach:
    {analiza.miesiace().sort_values('kwota', ascending=False).iloc[0]['miesiac']} - {round(analiza.miesiace().sort_values('kwota', ascending=False).iloc[0]['kwota'], 2)} PLN
    ''')
        elif choice == '4':
            print(analiza.filtruj(input('Podaj kategorie: '), float(input('Podaj minimalna kwote: '))))
        elif choice == '5':
            print(analiza.najwieksze())
        elif choice == '6':
            analiza.wykresy()
        else:
            print('Niepoprawna opcja. Sprobuj ponownie.')

if __name__ == '__main__':
    main()