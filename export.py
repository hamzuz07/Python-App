"""
Esportazione: salva il report in un file Excel con più fogli,
pronto da condividere (cartella 'output/').

Uso:  py export.py
"""

import os

import pandas as pd

import report

PERCORSO_FILE = "dati/vendite.xlsx"
CARTELLA_OUTPUT = "output"
FILE_OUTPUT = "report_vendite.xlsx"


def _riepilogo(df):
    """Le metriche principali come piccola tabella (chiave / valore)."""
    prodotto_qta, qta = report.prodotto_piu_venduto_per_quantita(df)
    prodotto_fatt, fatt = report.prodotto_con_fatturato_piu_alto(df)
    dati = {
        "Fatturato totale": report.fatturato_totale(df),
        "Numero vendite": report.numero_vendite(df),
        "Valore medio vendita": report.valore_medio_vendita(df),
        "Prodotto più venduto (quantità)": f"{prodotto_qta} ({qta} unità)",
        "Prodotto col fatturato più alto": f"{prodotto_fatt} (€{fatt:,.2f})",
    }
    return pd.DataFrame(list(dati.items()), columns=["Metrica", "Valore"])


def esporta(percorso_file=PERCORSO_FILE):
    os.makedirs(CARTELLA_OUTPUT, exist_ok=True)
    df = report.carica_dati(percorso_file)
    percorso = os.path.join(CARTELLA_OUTPUT, FILE_OUTPUT)

    print("Esportazione report Excel...")
    with pd.ExcelWriter(percorso, engine="openpyxl") as writer:
        _riepilogo(df).to_excel(writer, sheet_name="Riepilogo", index=False)
        report.fatturato_per_categoria(df).to_frame("Fatturato").to_excel(
            writer, sheet_name="Per Categoria")
        report.fatturato_per_venditore(df).to_frame("Fatturato").to_excel(
            writer, sheet_name="Per Venditore")
        report.fatturato_per_mese(df).to_frame("Fatturato").to_excel(
            writer, sheet_name="Per Mese")
        df.groupby("Prodotto")["Totale"].sum().sort_values(
            ascending=False).to_frame("Fatturato").to_excel(
            writer, sheet_name="Per Prodotto")

    print(f"  creato: {percorso}")
    print("Fatto.")


if __name__ == "__main__":
    esporta()
