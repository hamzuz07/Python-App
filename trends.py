"""
Analisi degli andamenti (trend): crescita mese su mese, media mobile,
giorno della settimana migliore e giorno di picco.

Uso:  py trends.py
"""

import report

PERCORSO_FILE = "dati/vendite.xlsx"

GIORNI_IT = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]


def crescita_mensile(df):
    """Fatturato per mese con variazione percentuale rispetto al mese precedente."""
    mensile = report.fatturato_per_mese(df)
    variazione = mensile.pct_change() * 100  # NaN sul primo mese (non c'è un prima)
    return mensile, variazione


def media_mobile(df, finestra=7):
    """Fatturato giornaliero con media mobile su N giorni (smorza il rumore)."""
    giornaliero = df.groupby(df["Data"].dt.date)["Totale"].sum()
    return giornaliero, giornaliero.rolling(window=finestra).mean()


def fatturato_per_giorno_settimana(df):
    """Quanto si vende in media per ogni giorno della settimana."""
    df_copy = df.copy()
    df_copy["GiornoNum"] = df_copy["Data"].dt.weekday
    per_giorno = df_copy.groupby("GiornoNum")["Totale"].sum()
    per_giorno.index = [GIORNI_IT[i] for i in per_giorno.index]
    return per_giorno


def giorno_di_picco(df):
    """La singola giornata con più fatturato."""
    giornaliero = df.groupby(df["Data"].dt.date)["Totale"].sum()
    return giornaliero.idxmax(), giornaliero.max()


def analizza(percorso_file=PERCORSO_FILE):
    df = report.carica_dati(percorso_file)

    print("=== ANALISI ANDAMENTI ===\n")

    print("Crescita mese su mese:")
    mensile, variazione = crescita_mensile(df)
    for mese in mensile.index:
        v = variazione[mese]
        segno = "primo mese" if v != v else f"{v:+.1f}%"  # v!=v è vero solo per NaN
        print(f"  - {mese}: €{mensile[mese]:,.2f}  ({segno})")
    print()

    print("Giorno della settimana (fatturato totale):")
    per_giorno = fatturato_per_giorno_settimana(df)
    for giorno, valore in per_giorno.items():
        print(f"  - {giorno}: €{valore:,.2f}")
    print()

    data_picco, valore_picco = giorno_di_picco(df)
    print(f"Giornata di picco: {data_picco} (€{valore_picco:,.2f})")

    _, mobile = media_mobile(df, finestra=7)
    print(f"Media mobile 7gg (ultimo valore): €{mobile.dropna().iloc[-1]:,.2f}")
    print()

    print("=== FINE ANALISI ===")


if __name__ == "__main__":
    analizza()
