if __package__:
    from . import libs
else:
    import libs


class Nodo:
    def __init__(self, chiave):
        self.chiave = chiave
        self.sx = None
        self.dx = None
        self.p = None
        self.lista = []


class ABR:
    def __init__(self):
        self.radice = None
        self.n = 0

    def insert(self, chiave):
        """Inserisce la chiave le occorrenze duplicate sono conservate in una lista."""
        nuovo = Nodo(chiave)
        padre = None
        corrente = self.radice
        while corrente is not None:
            padre = corrente
            if chiave == corrente.chiave:
                nuovo.p = corrente
                corrente.lista.append(nuovo)
                self.n += 1
                return
            if chiave < corrente.chiave:
                corrente = corrente.sx
            else:
                corrente = corrente.dx

        nuovo.p = padre
        if padre is None:
            self.radice = nuovo
        elif chiave < padre.chiave:
            padre.sx = nuovo
        else:
            padre.dx = nuovo
        self.n += 1

    def cerca_tutte(self, chiave):
        """Restituisce il numero totale di occorrenze della chiave."""
        nodo = libs.search(self, chiave)
        if nodo is None:
            return 0
        return 1 + len(nodo.lista)

    def delete(self, chiave):
        """Elimina UNA occorrenza della chiave. Restituisce True se eliminata."""
        parent = None
        cur = self.radice
        while cur is not None and cur.chiave != chiave:
            parent = cur
            cur = cur.sx if chiave < cur.chiave else cur.dx
        if cur is None:
            return False

        if cur.lista:
            cur.lista.pop()
            self.n -= 1
            return True

        if cur.sx is not None and cur.dx is not None:
            succ = libs.successore(cur)
            cur.chiave = succ.chiave
            cur.lista = succ.lista
            for duplicato in cur.lista:
                duplicato.p = cur
            parent, cur = succ.p, succ

        figlio = cur.sx if cur.sx is not None else cur.dx
        if figlio is not None:
            figlio.p = parent
        if parent is None:
            self.radice = figlio
        elif parent.sx is cur:
            parent.sx = figlio
        else:
            parent.dx = figlio
        self.n -= 1
        return True


if __name__ == "__main__":
    import random
    import libs

    t = ABR()

    for _ in range(20):
        t.insert(random.randint(0, 5))

    print(libs.altezza(t))
