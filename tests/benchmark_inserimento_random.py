import random
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_DATA_DIR = Path(__file__).resolve().parent / "benchmark_data"
sys.path.insert(0, str(PROJECT_ROOT))

from src.ABR_booleano import ABR as ABRbooleano
from src.ABR_lista import ABR as ABRlist
from src.ABR_normale import ABR as ABRnorm


if __name__ == "__main__":
    TEST_DATA_DIR.mkdir(parents=True, exist_ok=True)

    n = 10
    p = 5
    ripetuti = 1000
    test = 500

    with open(TEST_DATA_DIR / "benchmark_inserimento_random_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(TEST_DATA_DIR / "benchmark_inserimento_random_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(TEST_DATA_DIR / "benchmark_inserimento_random_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in range(test):
            for _ in range(ripetuti):
                valori = []
                tnorm = ABRnorm()
                tbool = ABRbooleano()
                tlist = ABRlist()
                #for _ in range(n):
                valori=random.sample(range(0,10000),n)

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


    n = 10
    p = 10
    ripetuti = 100
    test = 250
    with open(TEST_DATA_DIR / "benchmark_inserimento_uguali_normale.txt", "w", encoding="utf-8") as file_normale, \
     open(TEST_DATA_DIR / "benchmark_inserimento_uguali_booleano.txt", "w", encoding="utf-8") as file_booleano, \
     open(TEST_DATA_DIR / "benchmark_inserimento_uguali_list.txt", "w", encoding="utf-8") as file_lista:
        for _ in range(test):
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