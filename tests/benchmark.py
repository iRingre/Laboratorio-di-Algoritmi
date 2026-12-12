import gc
import random
import sys
import time
import tracemalloc
from pathlib import Path
from tqdm import tqdm 

PROJECT_ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_DATA_DIR = Path(__file__).resolve().parent / "benchmark_data"
sys.path.insert(0, str(PROJECT_ROOT))

from src import libs
from src.ABR_booleano import ABR as ABRbooleano
from src.ABR_lista import ABR as ABRlist
from src.ABR_normale import ABR as ABRnorm
from src.graphs import crea_tutti_graphs


def benchmark_insert_random(n = 10, p = 10, ripetuti = 100, benchmark = int):
    """Parametri: `n` numero di valori che inizialmente verrano inseriti, successivamente implementati di `p`, `ripetuti` numero di ripetizioni di ogni inserimento con `n` valori, `benchmark` numero totale di benchmarck che andranno eseguiti
    \nfinzione che si occupa di srivere nei file `benchmark_inserimento_random_xxx.txt` il tempo di inserimento di `n` valori nelle varie impelementazioni di alberi binari.\n
    I valori 
    """
    with open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_inserimento_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Inserimento valori casuali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0,1000))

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
        for _ in tqdm(range(benchmark), desc="Eliminazione valori casuali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0, 1000))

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
        for _ in tqdm(range(benchmark), desc="Eliminazione valori uguali"):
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
        for _ in tqdm(range(benchmark), desc="Inserimento valori uguali"):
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


def benchmark_cerca_tutte_random(n=10, p=10, ripetuti=20, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Ricerca di tutte le occorrenze casuali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0, 1000))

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


def benchmark_cerca_tutte_uguali(n=10, p=10, ripetuti=20, benchmark=int):
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_cerca_tutte_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Ricerca di tutte le occorrenze uguali"):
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


def benchmark_altezza_random(n=10, p=10, ripetuti=100, benchmark=100):
    """Altezza dell'albero dopo aver inserito `n` valori casuali. Per l'ABR con lista e' l'altezza senza i duplicati (che stanno nelle liste)."""
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_altezza_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_altezza_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_altezza_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Altezza con valori casuali"):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                for _ in range(n):
                    valori.append(random.randint(0, 1000))

                for valore in valori:
                    tnorm.insert(valore)
                for valore in valori:
                    tbool.insert(valore)
                for valore in valori:
                    tlist.insert(valore)

                altezza_norm = libs.altezza(tnorm)
                altezza_bool = libs.altezza(tbool)
                altezza_list = libs.altezza(tlist)

                file_normale.write("ALTEZZA: [" + str(altezza_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("ALTEZZA: [" + str(altezza_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("ALTEZZA: [" + str(altezza_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_altezza_uguali(n=10, p=10, ripetuti=100, benchmark=100):
    """Altezza dell'albero dopo aver inserito `n` valori tutti uguali."""
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_altezza_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_altezza_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_altezza_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Altezza con valori uguali"):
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

                altezza_norm = libs.altezza(tnorm)
                altezza_bool = libs.altezza(tbool)
                altezza_list = libs.altezza(tlist)

                file_normale.write("ALTEZZA: [" + str(altezza_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("ALTEZZA: [" + str(altezza_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("ALTEZZA: [" + str(altezza_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_memoria_random(n=10, p=10, ripetuti=5, benchmark=100):
    """Byte occupati da un albero con `n` valori casuali (misurati con tracemalloc)."""
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_memoria_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_memoria_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_memoria_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Memoria valori casuali"):
            for _ in range(ripetuti):
                valori = []
                for _ in range(n):
                    valori.append(random.randint(0, 1000))

                gc.collect()
                tracemalloc.start()
                tnorm = ABRnorm()
                for valore in valori:
                    tnorm.insert(valore)
                memoria_norm, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                gc.collect()
                tracemalloc.start()
                tbool = ABRbooleano()
                for valore in valori:
                    tbool.insert(valore)
                memoria_bool, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                gc.collect()
                tracemalloc.start()
                tlist = ABRlist()
                for valore in valori:
                    tlist.insert(valore)
                memoria_list, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                file_normale.write("MEMORIA: [" + str(memoria_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("MEMORIA: [" + str(memoria_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("MEMORIA: [" + str(memoria_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


def benchmark_memoria_uguali(n=10, p=10, ripetuti=5, benchmark=100):
    """Byte occupati da un albero con `n` valori tutti uguali (misurati con tracemalloc)."""
    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(BENCHMARK_DATA_DIR / "benchmark_memoria_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(BENCHMARK_DATA_DIR / "benchmark_memoria_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(BENCHMARK_DATA_DIR / "benchmark_memoria_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in tqdm(range(benchmark), desc="Memoria valori uguali"):
            for _ in range(ripetuti):
                valori = []
                for _ in range(n):
                    valori.append(1)

                gc.collect()
                tracemalloc.start()
                tnorm = ABRnorm()
                for valore in valori:
                    tnorm.insert(valore)
                memoria_norm, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                gc.collect()
                tracemalloc.start()
                tbool = ABRbooleano()
                for valore in valori:
                    tbool.insert(valore)
                memoria_bool, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                gc.collect()
                tracemalloc.start()
                tlist = ABRlist()
                for valore in valori:
                    tlist.insert(valore)
                memoria_list, picco = tracemalloc.get_traced_memory()
                tracemalloc.stop()

                file_normale.write("MEMORIA: [" + str(memoria_norm) + "] VALORI: [" + str(n) + "] \n")
                file_booleano.write("MEMORIA: [" + str(memoria_bool) + "] VALORI: [" + str(n) + "] \n")
                file_lista.write("MEMORIA: [" + str(memoria_list) + "] VALORI: [" + str(n) + "] \n")
            n += p


if __name__ == "__main__":

    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=1000)
    parser.add_argument("--r", type=int, default=100)
    args = parser.parse_args()

    num =(int) (args.n/10)
    rip= (int)(args.r)

    BENCHMARK_DATA_DIR.mkdir(parents=True, exist_ok=True)
    benchmark_insert_random(ripetuti=rip,benchmark=num)
    benchmark_insert_uguale(ripetuti=rip,benchmark=num)
    benchmark_delete_random(ripetuti=rip,benchmark=num)
    benchmark_delete_uguali(ripetuti=rip,benchmark=num)
    benchmark_cerca_tutte_random(ripetuti=rip,benchmark=num)
    benchmark_cerca_tutte_uguali(ripetuti=rip,benchmark=num)
    benchmark_altezza_random(ripetuti=rip,benchmark=num)
    benchmark_altezza_uguali(ripetuti=rip,benchmark=num)
    benchmark_memoria_random(benchmark=num)
    benchmark_memoria_uguali(benchmark=num)
    crea_tutti_graphs()