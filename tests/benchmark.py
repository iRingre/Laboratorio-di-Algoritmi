import random
import sys
import time
from pathlib import Path
from tqdm import tqdm 

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_DATA_DIR = Path(__file__).resolve().parent / "benchmark_data"
sys.path.insert(0, str(PROJECT_ROOT))

from src.ABR_booleano import ABR as ABRbooleano
from src.ABR_lista import ABR as ABRlist
from src.ABR_normale import ABR as ABRnorm
from src.graphs import crea_tutti_graphs


def benchmark_insert_random(n = 10, p = 10, ripetuti = 1000, benchmark = int):
    """Parametri: `n` numero di valori che inizialmente verrano inseriti, successivamente implementati di `p`, `ripetuti` numero di ripetizioni di ogni inserimento con `n` valori, `benchmark` numero totale di benchmarck che andranno eseguiti
    \nfinzione che si occupa di srivere nei file `benchmark_inserimento_random_xxx.txt` il tempo di inserimento di `n` valori nelle varie impelementazioni di alberi binari.\n
    I valori 
    """
    with open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Benchmark inserimento random"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0,10000))

                start = time.perf_counter()
                for valore in valori:
                    tnorm.insert(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.insert(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.insert(valore)
                end = time.perf_counter()
                length_list = end - start
                file_normale.write("TEMPO: ["+ str(length_norm)+"] VALORI: ["+str(n)+"] \n")
                file_booleano.write("TEMPO: ["+ str(length_bool)+"] VALORI: ["+str(n)+"] \n")
                file_lista.write("TEMPO: ["+ str(length_list)+"] VALORI: ["+str(n)+"] \n")
            n += p


def benchmark_delete_random(n=10, p=10, ripetuti=100, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_delete_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_delete_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_delete_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Benchmark delete random"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0, 10000))

                for valore in valori:
                    tnorm.insert(valore)
                for valore in valori:
                    tbool.insert(valore)
                for valore in valori:
                    tlist.insert(valore)

                start = time.perf_counter()
                for valore in valori:
                    tnorm.delete(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.delete(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.delete(valore)
                end = time.perf_counter()
                length_list = end - start

                file_normale.write("TEMPO: [" + str(length_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("TEMPO: [" + str(length_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("TEMPO: [" + str(length_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_delete_uguali(n=10, p=10, ripetuti=100, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_delete_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_delete_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_delete_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Benchmark delete uguali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(1)

                for valore in valori:
                    tnorm.insert(valore)
                for valore in valori:
                    tbool.insert(valore)
                for valore in valori:
                    tlist.insert(valore)

                start = time.perf_counter()
                for valore in valori:
                    tnorm.delete(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.delete(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.delete(valore)
                end = time.perf_counter()
                length_list = end - start

                file_normale.write("TEMPO: [" + str(length_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("TEMPO: [" + str(length_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("TEMPO: [" + str(length_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_insert_uguale(n=10, p = 10, ripetuti = 100, benchmark= int):
    with open(BENCHMARK_DATA_DIR / "benchmark_inserimento_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Benchmark inserimento valori uguali"):
            for _ in range(ripetuti):
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                valori = []
                val = 1
                for _ in range(n):
                    valori.append(val)

                start = time.perf_counter()
                for valore in valori:
                    tnorm.insert(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.insert(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.insert(valore)
                end = time.perf_counter()
                length_list = end - start
                file_normale.write("TEMPO: ["+ str(length_norm)+"] VALORI: ["+str(n)+"] \n")
                file_booleano.write("TEMPO: ["+ str(length_bool)+"] VALORI: ["+str(n)+"] \n")
                file_lista.write("TEMPO: ["+ str(length_list)+"] VALORI: ["+str(n)+"] \n")
            n += p


def benchmark_cerca_tutte_random(n=10, p=10, ripetuti=100, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Benchmark ricerca tuttii valori uguali a chiave random"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0, 10000))

                for valore in valori:
                    tnorm.insert(valore)
                for valore in valori:
                    tbool.insert(valore)
                for valore in valori:
                    tlist.insert(valore)

                start = time.perf_counter()
                for valore in valori:
                    tnorm.cerca_tutte(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.cerca_tutte(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.cerca_tutte(valore)
                end = time.perf_counter()
                length_list = end - start

                file_normale.write("TEMPO: [" + str(length_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("TEMPO: [" + str(length_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("TEMPO: [" + str(length_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_cerca_tutte_uguali(n=10, p=10, ripetuti=100, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for i in tqdm(range(benchmark), desc="Benchmark ricerca tutti i valori uguali a chiave uguali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(1)

                for valore in valori:
                    tnorm.insert(valore)
                for valore in valori:
                    tbool.insert(valore)
                for valore in valori:
                    tlist.insert(valore)

                start = time.perf_counter()
                for valore in valori:
                    tnorm.cerca_tutte(valore)
                end = time.perf_counter()
                length_norm = end - start

                start = time.perf_counter()
                for valore in valori:
                    tbool.cerca_tutte(valore)
                end = time.perf_counter()
                length_bool = end - start

                start = time.perf_counter()
                for valore in valori:
                    tlist.cerca_tutte(valore)
                end = time.perf_counter()
                length_list = end - start

                file_normale.write("TEMPO: [" + str(length_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("TEMPO: [" + str(length_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("TEMPO: [" + str(length_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark", type=int, default=50)
    args = parser.parse_args()

    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    benchmark_insert_random(benchmark=args.benchmark)
    benchmark_insert_uguale(benchmark=args.benchmark)
    benchmark_delete_random(benchmark=args.benchmark)
    benchmark_delete_uguali(benchmark=args.benchmark)
    benchmark_cerca_tutte_random(benchmark=args.benchmark)
    benchmark_cerca_tutte_uguali(benchmark=args.benchmark)
    crea_tutti_graphs()