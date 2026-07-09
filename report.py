import pandas as pd


def carica_dati(percorso_file):
    """Legge il file Excel e aggiunge una colonna 'Totale' (quantità x prezzo)."""
    df = pd.read_excel(percorso_file)
    df["Data"] = pd.to_datetime(df["Data"])
    df["Totale"] = df["Quantita"] * df["Prezzo Unitario"]
    return df


def carica_piu_file(percorsi):
    """Legge più file Excel e li unisce in un unico DataFrame."""
    pezzi = [carica_dati(p) for p in percorsi]
    return pd.concat(pezzi, ignore_index=True)


def fatturato_totale(df):
    return df["Totale"].sum()


def numero_vendite(df):
    return len(df)


def valore_medio_vendita(df):
    return df["Totale"].mean()


def prodotto_piu_venduto_per_quantita(df):
    risultato = df.groupby("Prodotto")["Quantita"].sum()
    return risultato.idxmax(), risultato.max()

def prodotto_con_fatturato_piu_alto(df):
    risultato = df.groupby("Prodotto")["Totale"].sum()
    return risultato.idxmax(), risultato.max()


def fatturato_per_categoria(df):
    return df.groupby("Categoria")["Totale"].sum().sort_values(ascending=False)


def fatturato_per_venditore(df):
    return df.groupby("Venditore")["Totale"].sum().sort_values(ascending=False)


def vendite_per_venditore(df):
    return df.groupby("Venditore").size()


def fatturato_per_mese(df):
    df_copy = df.copy()
    df_copy["Mese"] = df_copy["Data"].dt.to_period("M")
    return df_copy.groupby("Mese")["Totale"].sum()
