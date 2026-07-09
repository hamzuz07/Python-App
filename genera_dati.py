"""
Generatore di dati: crea altri file Excel di vendite realistici,
usando lo stesso catalogo prodotti del file originale.

Uso:  py genera_dati.py

Crea dentro la cartella 'dati/':
  - vendite_q2_2026.xlsx   (aprile-giugno 2026)
  - vendite_2025.xlsx      (tutto l'anno 2025)
  - prodotti.xlsx          (catalogo prodotti di riferimento)
"""

import os
import random

import pandas as pd

# Catalogo prodotti: unica fonte di verità (prezzo coerente col file originale).
CATALOGO = [
    {"Prodotto": "Zaino", "Categoria": "Accessori", "Prezzo Unitario": 40.0},
    {"Prodotto": "Borraccia", "Categoria": "Accessori", "Prezzo Unitario": 12.0},
    {"Prodotto": "Penna", "Categoria": "Cancelleria", "Prezzo Unitario": 1.2},
    {"Prodotto": "Quaderno", "Categoria": "Cancelleria", "Prezzo Unitario": 3.5},
    {"Prodotto": "Cuffie", "Categoria": "Elettronica", "Prezzo Unitario": 35.0},
    {"Prodotto": "Mouse", "Categoria": "Elettronica", "Prezzo Unitario": 15.0},
    {"Prodotto": "Tastiera", "Categoria": "Elettronica", "Prezzo Unitario": 45.0},
    {"Prodotto": "Monitor", "Categoria": "Elettronica", "Prezzo Unitario": 180.0},
]

VENDITORI = ["Sara", "Luca", "Marco", "Giulia"]

CARTELLA_DATI = "dati"


def genera_vendite(data_inizio, data_fine, vendite_al_giorno=3, seed=0):
    """Crea un DataFrame di vendite casuali ma realistiche tra due date."""
    random.seed(seed)  # seed fisso: rieseguendo si ottengono sempre gli stessi dati
    giorni = pd.date_range(data_inizio, data_fine, freq="D")

    righe = []
    for giorno in giorni:
        # Nel weekend si vende un po' di meno
        n = vendite_al_giorno
        if giorno.weekday() >= 5:
            n = max(1, vendite_al_giorno - 1)

        for _ in range(random.randint(1, n + 1)):
            prodotto = random.choice(CATALOGO)
            righe.append({
                "Data": giorno,
                "Prodotto": prodotto["Prodotto"],
                "Categoria": prodotto["Categoria"],
                "Quantita": random.randint(1, 8),
                "Prezzo Unitario": prodotto["Prezzo Unitario"],
                "Venditore": random.choice(VENDITORI),
            })

    return pd.DataFrame(righe)


def catalogo_dataframe():
    """Il catalogo prodotti come tabella, da salvare come file di riferimento."""
    return pd.DataFrame(CATALOGO)


def salva(df, nome_file):
    percorso = os.path.join(CARTELLA_DATI, nome_file)
    df.to_excel(percorso, index=False)
    print(f"  creato: {percorso}  ({len(df)} righe)")


def main():
    os.makedirs(CARTELLA_DATI, exist_ok=True)
    print("Generazione file Excel...")

    q2 = genera_vendite("2026-04-01", "2026-06-30", vendite_al_giorno=3, seed=1)
    salva(q2, "vendite_q2_2026.xlsx")

    anno = genera_vendite("2025-01-01", "2025-12-31", vendite_al_giorno=2, seed=2)
    salva(anno, "vendite_2025.xlsx")

    salva(catalogo_dataframe(), "prodotti.xlsx")

    print("Fatto.")


if __name__ == "__main__":
    main()
