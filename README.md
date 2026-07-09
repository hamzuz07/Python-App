# Analisi Vendite

Progetto Python per l'**analisi di dati di vendita** a partire da file Excel.
Calcola report, controlla la qualità dei dati, analizza gli andamenti, genera
grafici ed esporta tutto in Excel.

## Struttura del progetto

```
python api/
├── main.py            # Punto di ingresso: sceglie cosa eseguire
├── report.py          # Calcoli del report (fatturato, medie, raggruppamenti)
├── scanner.py         # Controllo qualità dei dati (mancanti, duplicati, outlier)
├── trends.py          # Analisi andamenti (crescita, media mobile, giorni)
├── charts.py          # Grafici PNG con matplotlib
├── export.py          # Esporta il report in Excel multi-foglio
├── genera_dati.py     # Crea altri file Excel di esempio
├── requirements.txt   # Librerie necessarie
├── dati/              # File Excel di ingresso
│   ├── vendite.xlsx
│   ├── vendite_q2_2026.xlsx
│   ├── vendite_2025.xlsx
│   └── prodotti.xlsx  # Catalogo prodotti
└── output/            # Grafici e report generati (creata in automatico)
```

## Installazione

Installa le librerie (in Thonny: Strumenti → Gestisci pacchetti):

```
pip install -r requirements.txt
```

## Come usarlo

Da terminale, dalla cartella del progetto:

```
py main.py            # report a video (predefinito)
py main.py scan       # controllo qualità dei dati
py main.py trends     # analisi degli andamenti
py main.py charts     # genera i grafici PNG in output/
py main.py export     # genera il report Excel in output/
py main.py genera     # crea altri file Excel di esempio in dati/
```

Per analizzare un file diverso da quello predefinito:

```
py main.py report --file dati/vendite_q2_2026.xlsx
```

In Thonny puoi anche aprire ed eseguire (F5) direttamente i singoli file
(`scanner.py`, `trends.py`, `charts.py`, `export.py`).

## Formato dei dati

Ogni file Excel in `dati/` deve avere queste colonne:

| Colonna | Descrizione |
|---|---|
| Data | Data della vendita |
| Prodotto | Nome del prodotto |
| Categoria | Categoria del prodotto |
| Quantita | Quantità venduta |
| Prezzo Unitario | Prezzo di una unità |
| Venditore | Chi ha effettuato la vendita |
