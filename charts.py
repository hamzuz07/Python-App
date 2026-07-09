"""
Grafici: trasforma il report in immagini PNG (cartella 'output/').

Uso:  py charts.py

Genera:
  - fatturato_categoria.png
  - fatturato_mese.png
  - top_prodotti.png
  - fatturato_venditore.png
"""

import os

import matplotlib
matplotlib.use("Agg")  # backend senza finestra: salva su file, non apre schermate
import matplotlib.pyplot as plt

import report

PERCORSO_FILE = "dati/vendite.xlsx"
CARTELLA_OUTPUT = "output"


def _salva(fig, nome_file):
    percorso = os.path.join(CARTELLA_OUTPUT, nome_file)
    fig.tight_layout()
    fig.savefig(percorso, dpi=120)
    plt.close(fig)
    print(f"  creato: {percorso}")


def grafico_categoria(df):
    dati = report.fatturato_per_categoria(df)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(dati.index, dati.values, color="#4C72B0")
    ax.set_title("Fatturato per categoria")
    ax.set_ylabel("Euro")
    _salva(fig, "fatturato_categoria.png")


def grafico_mese(df):
    dati = report.fatturato_per_mese(df)
    etichette = [str(m) for m in dati.index]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(etichette, dati.values, marker="o", color="#55A868")
    ax.set_title("Fatturato per mese")
    ax.set_ylabel("Euro")
    ax.grid(True, linestyle="--", alpha=0.4)
    _salva(fig, "fatturato_mese.png")


def grafico_top_prodotti(df, quanti=5):
    dati = df.groupby("Prodotto")["Totale"].sum().sort_values().tail(quanti)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh(dati.index, dati.values, color="#C44E52")
    ax.set_title(f"Top {quanti} prodotti per fatturato")
    ax.set_xlabel("Euro")
    _salva(fig, "top_prodotti.png")


def grafico_venditore(df):
    dati = report.fatturato_per_venditore(df)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(dati.index, dati.values, color="#8172B2")
    ax.set_title("Fatturato per venditore")
    ax.set_ylabel("Euro")
    _salva(fig, "fatturato_venditore.png")


def genera(percorso_file=PERCORSO_FILE):
    os.makedirs(CARTELLA_OUTPUT, exist_ok=True)
    df = report.carica_dati(percorso_file)
    print("Generazione grafici...")
    grafico_categoria(df)
    grafico_mese(df)
    grafico_top_prodotti(df)
    grafico_venditore(df)
    print("Fatto.")


if __name__ == "__main__":
    genera()
