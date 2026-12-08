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

def statystyki(df):
    liczba_transakcji = len(df)
    suma_wydatkow = round(df['kwota'].sum(), 2)
    # uzycie mean() z numpy
    srednia_wydatkow = round(np.mean(df['kwota']), 2)
    najmniejsza_kwota = df['kwota'].min()
    najwieksza_kwota = df['kwota'].max()
    return f'''Podstawowe statystyki:
    Liczba transakcji: {liczba_transakcji}
    Suma wydatkow: {suma_wydatkow} PLN
    Srednia wydatkow: {srednia_wydatkow} PLN
    Najmniejsza kwota: {najmniejsza_kwota} PLN
    Najwieksza kwota: {najwieksza_kwota} PLN'''

def wydatki_kategorii(df):
    df_temp = df[['kategoria', 'kwota']]
    df_grouped = df_temp.groupby('kategoria')['kwota'].sum().reset_index()
    df_grouped = df_grouped.sort_values('kwota', ascending=False)
    # udzial procentowy kazdej kategorii w łącznych wydatkach
    df_procent = df_grouped.copy()
    df_procent['udzial_procentowy'] = round((df_grouped['kwota'] / df_grouped['kwota'].sum()) * 100, 1)
    return df_grouped, df_procent[['kategoria', 'udzial_procentowy']]

def wydatki_miesiace(df):
    df_temp = df[['data', 'kwota']]
    df_temp['data'] = pd.to_datetime(df_temp['data'])
    df_temp["miesiac"] = df_temp["data"].dt.strftime("%Y-%m")
    df_grouped = df_temp.groupby('miesiac')['kwota'].sum().reset_index()
    df_grouped = df_grouped.sort_values('miesiac', ascending=True)
    return df_grouped

def filtruj_transakcje(df, kategoria, min_kwota):
    df_temp = df[['data', 'opis', 'kwota', 'kategoria']]
    df_filtered = df_temp[(df_temp['kategoria'] == kategoria) & (df_temp['kwota'] >= min_kwota)]
    if len(df_filtered) > 0:
        return df_filtered
    return f'Brak pasujących transakcji'

def najwieksze_wydatki(df):
    df_temp = df[['data', 'opis', 'kwota']]
    top5 = df_temp.sort_values('kwota', ascending=False)[:5]
    return top5

def wykresy(wedlug_kategorii, wedlug_miesiecy):
    # Wydatki wedlug kategorii
    plt.bar(wedlug_kategorii['kategoria'], wedlug_kategorii['kwota'])
    plt.title('Wydatki wedlug kategorii')
    plt.xlabel('Kategoria')
    plt.ylabel('Kwota [PLN]')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Wydatki w kolejnych miesiacach
    plt.plot(wedlug_miesiecy['miesiac'], wedlug_miesiecy['kwota'])
    plt.title('Wydatki w kolejnych miesiacach')
    plt.xlabel('Miesiąc')
    plt.ylabel('Kwota [PLN]')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():

    df = pd.read_csv('wydatki_2026.csv', encoding='utf-8-sig')

    print(f'Liczba wczytanych transakcji: {len(df)}')

    while True:
        print(MENU)

        choice = input('Wybierz opcje: ').strip()

        if choice == '0':
            print('Koniec programu')
            break
        elif choice == '1':
            print(statystyki(df))
        elif choice == '2':
            df_grouped, df_procent = wydatki_kategorii(df)
            print(f'''
    Kategoria o najwiekszej łacznej sumie wydatków:
    {df_grouped.iloc[0]['kategoria']} - {df_grouped.iloc[0]['kwota']} PLN
    Procentowy udział kazdej kategorii w łącznych wydatkach:
    {df_procent}''')
        elif choice == '3':
            print(f'''
    Wydatki w kolejnych miesiacach:
    {wydatki_miesiace(df)}
    Miesiąc o najwyższych wydatkach:
    {wydatki_miesiace(df).sort_values('kwota', ascending=False).iloc[0]['miesiac']} - {round(wydatki_miesiace(df).sort_values('kwota', ascending=False).iloc[0]['kwota'], 2)} PLN
    ''')
        elif choice == '4':
            print(filtruj_transakcje(df, input('Podaj kategorie: '), float(input('Podaj minimalna kwote: '))))
        elif choice == '5':
            print(najwieksze_wydatki(df))
        elif choice == '6':
            wykresy(wydatki_kategorii(df)[0], wydatki_miesiace(df))
        else:
            print('Niepoprawna opcja. Sprobuj ponownie.')

if __name__ == '__main__':
    main()