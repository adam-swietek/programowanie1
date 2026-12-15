import pandas as pd
import numpy as np

from wykresy import rysuj_wykresy

class AnalizaWydatkow:
    def __init__(self, sciezka):
        self.df = pd.read_csv(sciezka, encoding='utf-8-sig')
        self.df['data'] = pd.to_datetime(self.df['data'])
        self.df["miesiac"] = self.df["data"].dt.strftime("%Y-%m")

    def opis(self):
        return f'Liczba transakcji: {len(self.df)}, analizowany okres: {self.df["data"].min().strftime("%Y-%m")} - {self.df["data"].max().strftime("%Y-%m")}'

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
        rysuj_wykresy(self)