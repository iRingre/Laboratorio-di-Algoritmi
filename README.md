# Progetto di Laboratorio di Algoritmi

## Studente

Ringressi, Leonardo, 7120660

## Come eseguire il progetto

Posizionarsi nella radice del progetto e installare le dipendenze:

```powershell
cd C:\percorso\Laboratorio-di-Algoritmi
python -m pip install -r requirements.txt
```

### Verifica degli ABR

Per eseguire i test di correttezza delle tre implementazioni degli alberi binari di ricerca:

```powershell
python tests/test_correttezza.py -v
```

I test verificano inserimento, cancellazione, ricerca delle occorrenze, altezza e gestione delle chiavi duplicate.

### Esperimenti e risultati

Il programma principale degli esperimenti si avvia con:

```powershell
python tests/benchmark.py
```

E possibile impostare la dimensione approssimativa dei dati e il numero di ripetizioni:

```powershell
python tests/benchmark.py --n N --r R
```

- `--n N` indica il valore massimo approssimativo della dimensione dei dati. Il valore viene diviso per 10 per determinare il numero di punti di benchmark.
- `--r R` indica il numero di ripetizioni di ciascuna operazione in ogni punto. Il valore predefinito e' 100.

Esempio completo:

```powershell
python tests/benchmark.py --n 1000 --r 100
```

Per una prova rapida:

```powershell
python tests/benchmark.py --n 100 --r 10
```

Lo script esegue benchmark su inserimento, cancellazione, ricerca, altezza e memoria
per valori casuali e tutti uguali nelle tre varianti di ABR.

I risultati numerici vengono salvati in `tests/benchmark_data/`. Al termine degli
esperimenti vengono generati automaticamente i grafici PDF in `tests/graphs/`.

Per rigenerare esclusivamente i grafici:

```powershell
python src/graphs.py
```

### Notebook di ordinamento

Aprire `confronto_ordinamento.ipynb` in Jupyter Notebook o JupyterLab, quindi
selezionare **Kernel -> Restart & Run All**. Il notebook genera dati casuali,
esegue gli esperimenti e visualizza i risultati degli algoritmi selection sort
e quicksort.

## Esercizio 1: Gestione delle chiavi duplicate in un ABR

**Obiettivo.** Confrontare tre strategie per gestire chiavi duplicate in un albero binario di ricerca (ABR):

1. **Implementazione standard**, senza accorgimenti particolari per i duplicati.
2. **Implementazione con flag booleano** in ciascun nodo.
3. **Implementazione con lista di nodi**, in cui i nodi con la stessa chiave vengono mantenuti in una lista.

**Attività richieste.**

- Scrivere programmi Python (non notebook) che implementino le tre varianti e che eseguano una serie di test che permettano di individuare vantaggi e svantaggi di ciascuna.
- Progettare ed eseguire esperimenti adeguati, analizzandone i risultati.
- Redigere una relazione in LaTeX che descriva il lavoro svolto, seguendo le indicazioni presenti nella pagina Moodle del corso.

**Vincolo.** Le strutture dati devono essere implementate direttamente nel progetto: non è consentito usare librerie sviluppate da terzi né copiare codice altrui.

## Esercizio 2: Confronto tra algoritmi di ordinamento

**Obiettivo.** Confrontare gli algoritmi di ordinamento **selection sort** e **quicksort**, evidenziandone vantaggi e svantaggi.

**Attività richieste.** Realizzare un notebook Jupyter che:

- generi i dati di test, in modo che esecuzioni diverse producano dati diversi;
- esegua i test e produca i risultati;
- contenga, in celle Markdown al suo interno, sia la documentazione del codice sia la descrizione degli esperimenti.