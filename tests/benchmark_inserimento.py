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
    a = 10
    ripetuti = 100
    test = 500
    
    with open(TEST_DATA_DIR / "benchmark_inserimento_random_normale.txt", "w", encoding="utf-8") as file:
        for _ in range(test):
            for _ in range(ripetuti):
                tnorm = ABRnorm()
                start = time.time()
                for _ in range(n):
                    tnorm.insert(random.randint(0,10000))
                end = time.time()
                length = end - start
                file.write("TEMPO: ["+ str(length)+"] VALORI: ["+str(n)+"] \n")
            n += a
        file.close()

    n = 10
    with open(TEST_DATA_DIR / "benchmark_inserimento_random_booleano.txt", "w", encoding="utf-8") as file:
        for _ in range(test):
            for _ in range(ripetuti):
                tbool = ABRbooleano()
                start = time.time()
                for _ in range(n):
                    tbool.insert(random.randint(0,10000))
                end = time.time()
                length = end - start
                file.write("TEMPO: ["+ str(length)+"] VALORI: ["+str(n)+"] \n")
            n += a
        file.close()

    n = 10
    with open(TEST_DATA_DIR / "benchmark_inserimento_random_list.txt", "w", encoding="utf-8") as file:
        for _ in range(test):
            for _ in range(ripetuti):
                tlist = ABRlist()
                start = time.time()
                for _ in range(n):
                    tlist.insert(random.randint(0,10000))
                end = time.time()
                length = end - start
                file.write("TEMPO: ["+ str(length)+"] VALORI: ["+str(n)+"] \n")
            n += a
        file.close()
