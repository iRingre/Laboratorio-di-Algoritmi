import re
from pathlib import Path

import matplotlib

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_DIR = PROJECT_ROOT / "tests" / "benchmark_data"
BENCHMARK_FILES = {
    "ABR normale": "benchmark_inserimento_random_normale.txt",
    "ABR booleano": "benchmark_inserimento_random_booleano.txt",
    "ABR con lista": "benchmark_inserimento_random_list.txt",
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
            if tempo < 0:
                raise ValueError(
                    f"Tempo negativo in {percorso}, riga {numero_riga}"
                )
            tempi.setdefault(valori, []).append(tempo)

    if not tempi:
        raise ValueError(f"Il file benchmark è vuoto: {percorso}")

    return {
        valori: sum(misure) / len(misure)
        for valori, misure in sorted(tempi.items())
    }


def crea_grafico(cartella_dati=BENCHMARK_DIR, file_output=None):
    """Crea e salva il confronto dei tempi medi dei tre benchmark."""
    cartella_dati = Path(cartella_dati)
    if file_output is None:
        file_output = cartella_dati / "benchmark_inserimento_random.png"
    else:
        file_output = Path(file_output)

    percorsi = {
        nome: cartella_dati / nome_file
        for nome, nome_file in BENCHMARK_FILES.items()
    }
    mancanti = [str(percorso) for percorso in percorsi.values()
                if not percorso.is_file()]
    if mancanti:
        raise FileNotFoundError(
            "File benchmark mancanti: "
            + ", ".join(mancanti)
            + ". Generali prima eseguendo tests/benchmark_inserimento.py."
        )

    fig, asse = plt.subplots(figsize=(10, 6))
    for nome, percorso in percorsi.items():
        medie = leggi_benchmark(percorso)
        valori = list(medie)
        tempi_ms = [medie[valore] for valore in valori]
        asse.plot(valori, tempi_ms, label=nome)

    asse.set_title("Confronto dei tempi di inserimento negli ABR")
    asse.set_xlabel("Numero di valori inseriti")
    asse.set_ylabel("Tempo medio")
    asse.grid(True, alpha=0.3)
    asse.legend()
    fig.tight_layout()
    file_output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(file_output, dpi=150)
    plt.close(fig)
    return file_output


if __name__ == "__main__":
    percorso_grafico = crea_grafico()
    print(f"Grafico salvato in: {percorso_grafico}")
