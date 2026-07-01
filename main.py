import report

PERCORSO_FILE = "dati/vendite.xlsx"


def main():
    df = report.carica_dati(PERCORSO_FILE)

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


if __name__ == "__main__":
    main()
