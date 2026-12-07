import re
from pathlib import Path

import matplotlib

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_DIR = PROJECT_ROOT / "tests" / "benchmark_data"
GRAPH_OUTPUT_DIR = PROJECT_ROOT / "tests" / "graphs"
BENCHMARK_FILES_RANDOM = {
    "ABR normale": "benchmark_inserimento_random_normale.txt",
    "ABR booleano": "benchmark_inserimento_random_booleano.txt",
    "ABR con lista": "benchmark_inserimento_random_list.txt",
}
BENCHMARK_FILES_UGUALI = {
    "ABR normale": "benchmark_inserimento_uguali_normale.txt",
    "ABR booleano": "benchmark_inserimento_uguali_booleano.txt",
    "ABR con lista": "benchmark_inserimento_uguali_list.txt",
}
BENCHMARK_FILES_DELETE_RANDOM = {
    "ABR normale": "benchmark_delete_random_normale.txt",
    "ABR booleano": "benchmark_delete_random_booleano.txt",
    "ABR con lista": "benchmark_delete_random_list.txt",
}
BENCHMARK_FILES_DELETE_UGUALI = {
    "ABR normale": "benchmark_delete_uguali_normale.txt",
    "ABR booleano": "benchmark_delete_uguali_booleano.txt",
    "ABR con lista": "benchmark_delete_uguali_list.txt",
}
BENCHMARK_FILES_CERCA_RANDOM = {
    "ABR normale": "benchmark_cerca_tutte_random_normale.txt",
    "ABR booleano": "benchmark_cerca_tutte_random_booleano.txt",
    "ABR con lista": "benchmark_cerca_tutte_random_list.txt",
}
BENCHMARK_FILES_CERCA_UGUALI = {
    "ABR normale": "benchmark_cerca_tutte_uguali_normale.txt",
    "ABR booleano": "benchmark_cerca_tutte_uguali_booleano.txt",
    "ABR con lista": "benchmark_cerca_tutte_uguali_list.txt",
}
BENCHMARK_SCENARIOS = {
    "random": (
        BENCHMARK_FILES_RANDOM,
        "benchmark_inserimento_random.png",
        "Confronto dei tempi di inserimento negli ABR (valori casuali)",
        "Numero di valori inseriti",
    ),
    "uguali": (
        BENCHMARK_FILES_UGUALI,
        "benchmark_inserimento_uguali.png",
        "Confronto dei tempi di inserimento negli ABR (valori tutti uguali)",
        "Numero di valori inseriti",
    ),
    "delete_random": (
        BENCHMARK_FILES_DELETE_RANDOM,
        "benchmark_delete_random.png",
        "Confronto dei tempi di cancellazione negli ABR (valori casuali)",
        "Numero di valori cancellati",
    ),
    "delete_uguali": (
        BENCHMARK_FILES_DELETE_UGUALI,
        "benchmark_delete_uguali.png",
        "Confronto dei tempi di cancellazione negli ABR (valori tutti uguali)",
        "Numero di valori cancellati",
    ),
    "cerca_tutte_random": (
        BENCHMARK_FILES_CERCA_RANDOM,
        "benchmark_cerca_tutte_random.png",
        "Confronto dei tempi di cerca_tutte negli ABR (valori casuali)",
        "Numero di operazioni di ricerca",
    ),
    "cerca_tutte_uguali": (
        BENCHMARK_FILES_CERCA_UGUALI,
        "benchmark_cerca_tutte_uguali.png",
        "Confronto dei tempi di cerca_tutte negli ABR (valori tutti uguali)",
        "Numero di operazioni di ricerca",
    ),
}
BENCHMARK_LINE = re.compile(
    r"TEMPO:\s*\[([^\]]+)\]\s+VALORI:\s*\[(\d+)\]"
)


def leggi_benchmark(percorso):
    """Legge un file benchmark e restituisce il tempo medio per dimensione."""
    tempi = {}
    with percorso.open(encoding="utf-8") as file:
        for numero_riga, riga in enumerate(file, start=1):
            corrispondenza = BENCHMARK_LINE.fullmatch(riga.strip())
            if corrispondenza is None:
                raise ValueError(
                    f"Formato non valido in {percorso}, riga {numero_riga}"
                )

            tempo = float(corrispondenza.group(1))
            valori = int(corrispondenza.group(2))
            tempi.setdefault(valori, []).append(tempo)

    if not tempi:
        raise ValueError(f"Il file benchmark è vuoto: {percorso}")
    medie = {}
    for valori, misure in sorted(tempi.items()):
        medie[valori] = sum(misure) / len(misure)
    return medie


def crea_grafico(cartella_dati=BENCHMARK_DIR, file_output=None, scenario="random"):
    """Crea e salva il confronto dei tempi medi dei tre benchmark."""
    cartella_dati = Path(cartella_dati)
    if scenario not in BENCHMARK_SCENARIOS:
        raise ValueError(
            f"Scenario non valido: {scenario}. "
            f"Scegli tra: {', '.join(BENCHMARK_SCENARIOS)}"
        )

    file_benchmark, nome_output, titolo, etichetta_x = BENCHMARK_SCENARIOS[scenario]
    if file_output is None:
        file_output = GRAPH_OUTPUT_DIR / nome_output
    else:
        file_output = Path(file_output)

    percorsi = {}
    for nome, nome_file in file_benchmark.items():
        percorsi[nome] = cartella_dati / nome_file

    fig, asse = plt.subplots(figsize=(10, 6))
    for nome, percorso in percorsi.items():
        medie = leggi_benchmark(percorso)
        valori = list(medie)
        tempi = []
        for valore in valori:
            tempi.append(medie[valore])
        asse.plot(valori, tempi, label=nome)

    asse.set_title(titolo)
    asse.set_xlabel(etichetta_x)
    asse.set_ylabel("Tempo medio (s)")
    asse.grid(True, alpha=0.3)
    asse.legend()
    fig.tight_layout()
    file_output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(file_output, dpi=150)
    plt.close(fig)
    return file_output

def crea_tutti_graphs():
    for scenario in BENCHMARK_SCENARIOS:
        percorso_grafico = crea_grafico(scenario=scenario)
        print(f"Grafico salvato in: {percorso_grafico}")


if __name__ == "__main__":
    for scenario in BENCHMARK_SCENARIOS:
        percorso_grafico = crea_grafico(scenario=scenario)
        print(f"Grafico salvato in: {percorso_grafico}")