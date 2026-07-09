"""
Scanner dati: controlla la qualità del file vendite prima di fidarsi del report.
Segnala colonne, valori mancanti, duplicati, anomalie e valori fuori scala (outlier).

Uso:  py scanner.py
"""

import pandas as pd

PERCORSO_FILE = "dati/vendite.xlsx"

# Colonne che il resto del progetto (report.py) si aspetta di trovare
COLONNE_ATTESE = ["Data", "Prodotto", "Categoria", "Quantita", "Prezzo Unitario", "Venditore"]


def carica_grezzo(percorso_file):
    """Legge il file Excel SENZA trasformarlo, così vediamo i dati come sono davvero."""
    return pd.read_excel(percorso_file)


def controlla_colonne(df):
    """Verifica che ci siano tutte le colonne attese e segnala quelle in più."""
    presenti = list(df.columns)
    mancanti = [c for c in COLONNE_ATTESE if c not in presenti]
    extra = [c for c in presenti if c not in COLONNE_ATTESE]
    return presenti, mancanti, extra


def valori_mancanti(df):
    """Conta le celle vuote per ogni colonna."""
    return df.isnull().sum()


def righe_duplicate(df):
    """Numero di righe completamente identiche ad altre."""
    return int(df.duplicated().sum())


def statistiche_numeriche(df):
    """Min, max, media, mediana e deviazione standard per le colonne numeriche."""
    colonne = ["Quantita", "Prezzo Unitario", "Totale"]
    colonne = [c for c in colonne if c in df.columns]
    return df[colonne].describe().loc[["min", "max", "mean", "50%", "std"]]


def anomalie_logiche(df):
    """Valori che non hanno senso in dati di vendita (quantità/prezzo <= 0)."""
    problemi = {}
    if "Quantita" in df.columns:
        problemi["Quantita <= 0"] = int((df["Quantita"] <= 0).sum())
    if "Prezzo Unitario" in df.columns:
        problemi["Prezzo <= 0"] = int((df["Prezzo Unitario"] <= 0).sum())
    return problemi


def outlier_iqr(df, colonna):
    """Trova i valori 'fuori scala' con il metodo IQR (i classici baffi del boxplot)."""
    if colonna not in df.columns:
        return 0, None, None
    q1 = df[colonna].quantile(0.25)
    q3 = df[colonna].quantile(0.75)
    iqr = q3 - q1
    limite_basso = q1 - 1.5 * iqr
    limite_alto = q3 + 1.5 * iqr
    fuori = df[(df[colonna] < limite_basso) | (df[colonna] > limite_alto)]
    return len(fuori), limite_basso, limite_alto


def controlla_date(df):
    """Converte la colonna Data e segnala date non valide e l'intervallo coperto."""
    date = pd.to_datetime(df["Data"], errors="coerce")
    non_valide = int(date.isnull().sum())
    return non_valide, date.min(), date.max()


def scansiona(percorso_file=PERCORSO_FILE):
    df = carica_grezzo(percorso_file)

    print("=== SCANNER QUALITA DATI ===\n")
    print(f"File: {percorso_file}")
    print(f"Righe: {len(df)}   Colonne: {len(df.columns)}\n")

    # 1. Struttura
    presenti, mancanti, extra = controlla_colonne(df)
    print("Colonne trovate:", ", ".join(presenti))
    if mancanti:
        print("  ATTENZIONE colonne mancanti:", ", ".join(mancanti))
    if extra:
        print("  Colonne non previste:", ", ".join(extra))
    if not mancanti and not extra:
        print("  OK: struttura corrisponde a quella attesa.")
    print()

    # 2. Valori mancanti
    print("Valori mancanti per colonna:")
    mancanti_serie = valori_mancanti(df)
    if mancanti_serie.sum() == 0:
        print("  OK: nessuna cella vuota.")
    else:
        for col, n in mancanti_serie.items():
            if n > 0:
                print(f"  - {col}: {n}")
    print()

    # 3. Duplicati
    dup = righe_duplicate(df)
    print(f"Righe duplicate: {dup}" + ("  (OK)" if dup == 0 else "  <-- da controllare"))
    print()

    # 4. Anomalie logiche
    print("Anomalie logiche:")
    problemi = anomalie_logiche(df)
    if sum(problemi.values()) == 0:
        print("  OK: nessun valore negativo o nullo.")
    else:
        for descrizione, n in problemi.items():
            print(f"  - {descrizione}: {n} righe")
    print()

    # 5. Date
    non_valide, data_min, data_max = controlla_date(df)
    print("Date:")
    print(f"  Intervallo: {data_min.date()} -> {data_max.date()}")
    print(f"  Date non valide: {non_valide}" + ("  (OK)" if non_valide == 0 else "  <-- da correggere"))
    print()

    # 6. Statistiche numeriche (serve la colonna Totale, la ricreiamo qui)
    if "Quantita" in df.columns and "Prezzo Unitario" in df.columns:
        df["Totale"] = df["Quantita"] * df["Prezzo Unitario"]
    print("Statistiche numeriche:")
    print(statistiche_numeriche(df).round(2).to_string())
    print()

    # 7. Outlier
    print("Valori fuori scala (metodo IQR):")
    for colonna in ["Quantita", "Prezzo Unitario", "Totale"]:
        n, basso, alto = outlier_iqr(df, colonna)
        if basso is not None:
            print(f"  - {colonna}: {n} outlier (attesi tra {basso:.2f} e {alto:.2f})")
    print()

    print("=== FINE SCANSIONE ===")


if __name__ == "__main__":
    scansiona()
