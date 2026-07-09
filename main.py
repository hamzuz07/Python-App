"""
Punto di ingresso del progetto di analisi vendite.

Uso da terminale:
    py main.py            -> report a video (comando predefinito)
    py main.py report     -> report a video
    py main.py scan       -> controllo qualità dei dati
    py main.py trends     -> analisi degli andamenti
    py main.py charts     -> genera i grafici PNG in output/
    py main.py export     -> genera il report Excel in output/
    py main.py genera     -> crea altri file Excel di esempio in dati/

Opzione comune:
    --file dati/vendite_q2_2026.xlsx   -> analizza un file diverso
"""

import argparse

import report

PERCORSO_FILE = "dati/vendite.xlsx"


def stampa_report(df):
    print("=== REPORT VENDITE ===\n")

    totale = report.fatturato_totale(df)
    n_vendite = report.numero_vendite(df)
    media = report.valore_medio_vendita(df)

    print(f"Fatturato totale: €{totale:,.2f}")
    print(f"Numero vendite: {n_vendite}")
    print(f"Valore medio per vendita: €{media:,.2f}\n")

    prodotto_qta, qta = report.prodotto_piu_venduto_per_quantita(df)
    print(f"Prodotto più venduto (per quantità): {prodotto_qta} ({qta} unità)")

    prodotto_fatt, fatt = report.prodotto_con_fatturato_piu_alto(df)
    print(f"Prodotto col fatturato più alto: {prodotto_fatt} (€{fatt:,.2f})\n")

    print("Fatturato per categoria:")
    cat = report.fatturato_per_categoria(df)
    for nome, valore in cat.items():
        percentuale = (valore / totale) * 100
        print(f"  - {nome}: €{valore:,.2f} ({percentuale:.0f}%)")

    print("\nFatturato per venditore:")
    vend = report.fatturato_per_venditore(df)
    n_vendite_per_venditore = report.vendite_per_venditore(df)
    for nome, valore in vend.items():
        n = n_vendite_per_venditore[nome]
        print(f"  - {nome}: €{valore:,.2f} ({n} vendite)")

    print("\nFatturato per mese:")
    mensile = report.fatturato_per_mese(df)
    for mese, valore in mensile.items():
        print(f"  - {mese}: €{valore:,.2f}")


def comando_report(file_dati):
    df = report.carica_dati(file_dati)
    stampa_report(df)


def comando_scan(file_dati):
    import scanner
    scanner.scansiona(file_dati)


def comando_trends(file_dati):
    import trends
    trends.analizza(file_dati)


def comando_charts(file_dati):
    import charts
    charts.genera(file_dati)


def comando_export(file_dati):
    import export
    export.esporta(file_dati)


def comando_genera(_file_dati):
    import genera_dati
    genera_dati.main()


COMANDI = {
    "report": comando_report,
    "scan": comando_scan,
    "trends": comando_trends,
    "charts": comando_charts,
    "export": comando_export,
    "genera": comando_genera,
}


def main():
    parser = argparse.ArgumentParser(description="Analisi vendite")
    parser.add_argument("comando", nargs="?", default="report", choices=COMANDI.keys(),
                        help="cosa eseguire (predefinito: report)")
    parser.add_argument("--file", default=PERCORSO_FILE,
                        help="file Excel da analizzare")
    args = parser.parse_args()

    COMANDI[args.comando](args.file)


if __name__ == "__main__":
    main()
