from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_DIR = PROJECT_ROOT / "tests" / "benchmark_data"
GRAPH_OUTPUT_DIR = PROJECT_ROOT / "tests" / "graphs"

# nome nella legenda -> parte finale del nome del file
VARIANTI = {
    "ABR normale": "normale",
    "ABR booleano": "booleano",
    "ABR con lista": "list",
}

# nome scenario -> (inizio del nome dei file, titolo del grafico, etichetta asse x)
SCENARI = {
    "random": (
        "benchmark_inserimento_random",
        "Tempo di inserimento negli ABR (valori casuali)",
        "Numero di valori inseriti",
    ),
    "uguali": (
        "benchmark_inserimento_uguali",
        "Tempo di inserimento negli ABR (valori tutti uguali)",
        "Numero di valori inseriti",
    ),
    "delete_random": (
        "benchmark_delete_random",
        "Tempo di cancellazione negli ABR (valori casuali)",
        "Numero di valori cancellati",
    ),
    "delete_uguali": (
        "benchmark_delete_uguali",
        "Tempo di cancellazione negli ABR (valori tutti uguali)",
        "Numero di valori cancellati",
    ),
    "cerca_tutte_random": (
        "benchmark_cerca_tutte_random",
        "Tempo di cerca_tutte negli ABR (valori casuali)",
        "Numero di operazioni di ricerca",
    ),
    "cerca_tutte_uguali": (
        "benchmark_cerca_tutte_uguali",
        "Tempo di cerca_tutte negli ABR (valori tutti uguali)",
        "Numero di operazioni di ricerca",
    ),
    "altezza_random": (
        "benchmark_altezza_random",
        "Altezza degli ABR (valori casuali)",
        "Numero di valori inseriti",
    ),
    "altezza_uguali": (
        "benchmark_altezza_uguali",
        "Altezza degli ABR (valori tutti uguali)",
        "Numero di valori inseriti",
    ),
    "memoria_random": (
        "benchmark_memoria_random",
        "Memoria occupata dagli ABR (valori casuali)",
        "Numero di valori inseriti",
    ),
    "memoria_uguali": (
        "benchmark_memoria_uguali",
        "Memoria occupata dagli ABR (valori tutti uguali)",
        "Numero di valori inseriti",
    ),
}


def leggi_benchmark(percorso):
    """Legge un file e restituisce due liste: i valori e il tempo medio di ognuno.

    Ogni riga del file ha questa forma:  TEMPO: [0.0012] VALORI: [10]
    """
    tempi_per_valore = {}
    file = open(percorso, encoding="utf-8")
    for riga in file:
        riga = riga.replace("[", " ").replace("]", " ")
        pezzi = riga.split()
        if len(pezzi) != 4:
            continue
        tempo = float(pezzi[1])
        valori = int(pezzi[3])
        if valori not in tempi_per_valore:
            tempi_per_valore[valori] = []
        tempi_per_valore[valori].append(tempo)
    file.close()

    lista_valori = sorted(tempi_per_valore)
    lista_medie = []
    for valori in lista_valori:
        misure = tempi_per_valore[valori]
        lista_medie.append(sum(misure) / len(misure))
    return lista_valori, lista_medie


def rendi_cumulativo(tempi):

    cumulativi = []
    somma = 0
    for tempo in tempi:
        somma = somma + tempo
        cumulativi.append(somma)
    return cumulativi


def crea_grafico(scenario="random", cartella_dati=BENCHMARK_DIR):
    """Crea e salva il grafico di uno scenario, con una linea per ogni ABR."""
    if scenario not in SCENARI:
        raise ValueError("Scenario non valido: " + scenario)

    prefisso, titolo, etichetta_x = SCENARI[scenario]

    for suffisso in VARIANTI.values():
        percorso = Path(cartella_dati) / (prefisso + "_" + suffisso + ".txt")
        if not percorso.exists():
            print("File mancante, scenario saltato:", percorso)
            return None

    fig, asse = plt.subplots(figsize=(10, 6))
    for nome, suffisso in VARIANTI.items():
        percorso = Path(cartella_dati) / (prefisso + "_" + suffisso + ".txt")
        valori, tempi = leggi_benchmark(percorso)
        if "altezza" not in prefisso and "memoria" not in prefisso:
            tempi = rendi_cumulativo(tempi)
        asse.plot(valori, tempi, label=nome)

    asse.set_title(titolo)
    asse.set_xlabel(etichetta_x)
    if "altezza" in prefisso:
        asse.set_ylabel("Altezza")
    elif "memoria" in prefisso:
        asse.set_ylabel("Memoria (byte)")
    else:
        asse.set_ylabel("Tempo (s, cumulativo)")
    asse.grid(True, alpha=0.3)
    asse.legend()
    fig.tight_layout()

    GRAPH_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    file_output = GRAPH_OUTPUT_DIR / (prefisso + ".pdf")
    fig.savefig(file_output, dpi=150)
    plt.close(fig)
    return file_output


def crea_tutti_graphs():
    for scenario in SCENARI:
        percorso_grafico = crea_grafico(scenario)
        if percorso_grafico is not None:
            print("Grafico salvato in:", percorso_grafico)


if __name__ == "__main__":
    crea_tutti_graphs()