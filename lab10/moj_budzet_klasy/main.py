import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

MENU = '''========== MOJ BUDZET ==========
1. Podstawowe statystyki
2. Wydatki wedlug kategorii
3. Wydatki w kolejnych miesiacach
4. Filtruj transakcje
5. Najwieksze wydatki
6. Wykresy
0. Zakoncz
================================'''

class AnalizaWydatkow:
    def __init__(self, sciezka):
        self.df = pd.read_csv(sciezka, encoding='utf-8-sig')
        self.df['data'] = pd.to_datetime(self.df['data'])
        self.df["miesiac"] = self.df["data"].dt.strftime("%Y-%m")

    def statystyki(self):
        liczba_transakcji = len(self.df)
        suma_wydatkow = round(self.df['kwota'].sum(), 2)
        # uzycie mean() z numpy
        srednia_wydatkow = round(np.mean(self.df['kwota']), 2)
        najmniejsza_kwota = self.df['kwota'].min()
        najwieksza_kwota = self.df['kwota'].max()
        return f'''Podstawowe statystyki:
        Liczba transakcji: {liczba_transakcji}
        Suma wydatkow: {suma_wydatkow} PLN
        Srednia wydatkow: {srednia_wydatkow} PLN
        Najmniejsza kwota: {najmniejsza_kwota} PLN
        Najwieksza kwota: {najwieksza_kwota} PLN'''

    def kategorie(self):
        df_temp = self.df[['kategoria', 'kwota']]
        df_grouped = df_temp.groupby('kategoria')['kwota'].sum().reset_index()
        df_grouped = df_grouped.sort_values('kwota', ascending=False)
        # udzial procentowy kazdej kategorii w łącznych wydatkach
        df_procent = df_grouped.copy()
        df_procent['udzial_procentowy'] = round((df_grouped['kwota'] / df_grouped['kwota'].sum()) * 100, 1)
        return df_grouped, df_procent[['kategoria', 'udzial_procentowy']]

    def miesiace(self):
        df_temp = self.df[['data', 'kwota', 'miesiac']]
        df_grouped = df_temp.groupby('miesiac')['kwota'].sum().reset_index()
        df_grouped = df_grouped.sort_values('miesiac', ascending=True)
        return df_grouped

    def filtruj(self, kategoria, min_kwota):
        df_temp = self.df[['data', 'opis', 'kwota', 'kategoria']]
        df_filtered = df_temp[(df_temp['kategoria'] == kategoria) & (df_temp['kwota'] >= min_kwota)]
        if len(df_filtered) > 0:
            return df_filtered
        return f'Brak pasujących transakcji'

    def najwieksze(self):
        df_temp = self.df[['data', 'opis', 'kwota']]
        top5 = df_temp.sort_values('kwota', ascending=False)[:5]
        return top5

    def wykresy(self):
        # Wydatki wedlug kategorii

        x = self.kategorie()[0]['kategoria']
        y = self.kategorie()[0]['kwota']

        plt.bar(x, y)
        plt.title('Wydatki wedlug kategorii')
        plt.xlabel('Kategoria')
        plt.ylabel('Kwota [PLN]')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

        # Wydatki w kolejnych miesiacach

        x = self.miesiace()['miesiac']
        y = self.miesiace()['kwota']

        plt.plot(x, y)
        plt.title('Wydatki w kolejnych miesiacach')
        plt.xlabel('Miesiąc')
        plt.ylabel('Kwota [PLN]')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

def main():
    analiza = AnalizaWydatkow("wydatki_2026.csv")

    print(f'Wczytano: {len(analiza.df)}, transakcji')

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