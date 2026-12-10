"""Test di correttezza delle tre varianti di ABR.

Si eseguono dalla cartella principale del progetto con:
    python tests/test_correttezza.py
"""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import libs
from src.ABR_booleano import ABR as ABRbooleano
from src.ABR_lista import ABR as ABRlista
from src.ABR_normale import ABR as ABRnormale

VARIANTI = [ABRnormale, ABRbooleano, ABRlista]


def crea_albero(classe, chiavi):
    albero = classe()
    for chiave in chiavi:
        albero.insert(chiave)
    return albero


def chiavi_in_ordine(root):
    """Restituisce le chiavi in ordine crescente, duplicati compresi."""
    if root is None:
        return []

    copie = 1 + len(getattr(root, "lista", []))

    return chiavi_in_ordine(root.sx) + [root.chiave] * copie + chiavi_in_ordine(root.dx)


class TestCorrettezza(unittest.TestCase):

    def controlla(self, albero, attese):
        """Controlla che l'albero contenga esattamente le chiavi attese."""
        # Se la visita simmetrica e' ordinata, la proprieta' di ABR e' rispettata
        self.assertEqual(chiavi_in_ordine(albero.radice), sorted(attese))
        self.assertEqual(albero.n, len(attese))

        # I puntatori al padre devono essere coerenti (li usa successore)
        if albero.radice is not None:
            self.assertIsNone(albero.radice.p)
            pila = [albero.radice]
            while pila:
                nodo = pila.pop()
                for figlio in (nodo.sx, nodo.dx):
                    if figlio is not None:
                        self.assertIs(figlio.p, nodo)
                        pila.append(figlio)

    def test_albero_vuoto(self):
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                albero = classe()
                self.assertEqual(albero.cerca_tutte(5), 0)
                self.assertFalse(albero.delete(5))
                self.assertEqual(libs.altezza(albero), 0)
                self.controlla(albero, [])

    def test_inserimento_chiavi_distinte(self):
        chiavi = [50, 30, 70, 20, 40, 60, 80]
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                albero = crea_albero(classe, chiavi)
                self.controlla(albero, chiavi)
                for chiave in chiavi:
                    self.assertEqual(albero.cerca_tutte(chiave), 1)
                self.assertEqual(albero.cerca_tutte(99), 0)

    def test_inserimento_duplicati(self):
        chiavi = [5, 3, 8, 5, 3, 5]
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                albero = crea_albero(classe, chiavi)
                self.controlla(albero, chiavi)
                self.assertEqual(albero.cerca_tutte(5), 3)
                self.assertEqual(albero.cerca_tutte(3), 2)
                self.assertEqual(albero.cerca_tutte(8), 1)

    def test_cancellazione(self):
        chiavi = [50, 30, 70, 20, 40, 60, 80, 65]
        casi = {
            "foglia": 20,
            "nodo con un figlio": 60,
            "nodo con due figli": 70,
            "radice": 50,
        }
        for classe in VARIANTI:
            for caso, chiave in casi.items():
                with self.subTest(variante=classe.__module__, caso=caso):
                    albero = crea_albero(classe, chiavi)
                    self.assertTrue(albero.delete(chiave))
                    attese = chiavi.copy()
                    attese.remove(chiave)
                    self.controlla(albero, attese)

    def test_cancellazione_chiave_assente(self):
        chiavi = [5, 3, 8]
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                albero = crea_albero(classe, chiavi)
                self.assertFalse(albero.delete(100))
                self.controlla(albero, chiavi)

    def test_cancellazione_chiavi_tutte_uguali(self):
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                albero = crea_albero(classe, [7] * 10)
                # ogni delete deve togliere una sola occorrenza
                for rimaste in range(9, -1, -1):
                    self.assertTrue(albero.delete(7))
                    self.assertEqual(albero.cerca_tutte(7), rimaste)
                    self.controlla(albero, [7] * rimaste)
                self.assertFalse(albero.delete(7))

    def test_altezza_con_chiavi_uguali(self):
        chiavi = [1] * 100
        altezze = {}
        for classe in VARIANTI:
            altezze[classe] = libs.altezza(crea_albero(classe, chiavi))
        self.assertEqual(altezze[ABRnormale], 100)   # diventa una catena
        self.assertLess(altezze[ABRbooleano], 100)   # il flag distribuisce i nodi
        self.assertEqual(altezze[ABRlista], 1)       # un solo nodo nell'albero

    def test_operazioni_casuali(self):
        """Inserimenti e cancellazioni a caso, confrontati con una lista Python."""
        for classe in VARIANTI:
            with self.subTest(variante=classe.__module__):
                generatore = random.Random(42)  # seme fisso: test ripetibile
                albero = classe()
                attese = []
                for _ in range(2000):
                    chiave = generatore.randint(0, 20)  # pochi valori: molti duplicati
                    if generatore.random() < 0.6:
                        albero.insert(chiave)
                        attese.append(chiave)
                    else:
                        self.assertEqual(albero.delete(chiave), chiave in attese)
                        if chiave in attese:
                            attese.remove(chiave)
                    self.assertEqual(albero.cerca_tutte(chiave), attese.count(chiave))
                    self.controlla(albero, attese)


if __name__ == "__main__":
    unittest.main(verbosity=2)
