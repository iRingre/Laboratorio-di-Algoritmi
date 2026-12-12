Ringressi Leonardo 7120660

LABORATORIO DI ALGORITMI

Descrizione degli esercizi
1. Gestione delle chiavi duplicate in un albero binario di ricerca (ABR), confrontando
   un'implementazione normale, una con flag booleano e una con lista di nodi.
2. Confronto tra gli algoritmi selection sort e quicksort in un notebook Jupyter.

REQUISITI
- Python 3
- pip

Posizionarsi in una cartella e aprire un terminale nella radice del progetto, cioe'
nella cartella che contiene tests/, src/ e requirements.txt.

Su Windows:
cd C:\percorso\Laboratorio-di-Algoritmi

Installazione delle dipendenze:
python -m pip install -r requirements.txt

VERIFICA DEL CODICE DEGLI ABR
Per eseguire i test di correttezza delle tre implementazioni:
python tests/test_correttezza.py -v

I test verificano inserimento, cancellazione, ricerca delle occorrenze, altezza
e gestione delle chiavi duplicate.

ESPERIMENTI E RISULTATI ATTESI
Il programma principale degli esperimenti si avvia con:
python tests/benchmark.py

Opzioni disponibili:
python tests/benchmark.py --n N --r R

- --n N indica il valore massimo approssimativo della dimensione dei dati.
  Il valore viene diviso per 10 per determinare il numero di punti di benchmark.
- --r R indica il numero di ripetizioni di ciascuna operazione in ogni punto.
  Il valore predefinito e' 100.

Esempio completo:
python tests/benchmark.py --n 1000 --r 100

Questo esempio è stato utilizzato per generare i grafici presenti sulla relazione.

I valori predefiniti corrispondono a circa 100 punti, ripetuti 100 volte.
L'esecuzione completa puo' richiedere molto tempo.

Per una prova rapida, con pochi punti e poche ripetizioni:
python tests/benchmark.py --n 100 --r 10

Lo script esegue i benchmark su:
- inserimento di valori casuali;
- inserimento di valori tutti uguali;
- cancellazione di valori casuali;
- cancellazione di valori tutti uguali;
- ricerca di tutte le occorrenze con valori casuali;
- ricerca di tutte le occorrenze con valori tutti uguali;
- altezza degli alberi con valori casuali;
- altezza degli alberi con valori tutti uguali;
- memoria occupata con valori casuali;
- memoria occupata con valori tutti uguali.

I risultati numerici vengono salvati nei file .txt in tests/benchmark_data/.
Al termine degli esperimenti, il programma genera automaticamente i grafici
PDF in tests/graphs/.

Per rigenerare esclusivamente i grafici a partire dai file gia' presenti:
python src/graphs.py
