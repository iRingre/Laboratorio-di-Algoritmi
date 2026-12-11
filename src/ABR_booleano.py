if __package__:
    from . import libs
else:
    import libs

class Node:
    def __init__(self, chiave):
        self.chiave = chiave
        self.sx = None
        self.dx = None
        self.p = None
        self.dupl = False

    def change(self):
            self.dupl = not self.dupl

    
class ABR:
    def __init__(self):
        self.radice = None
        self.n = 0

    def insert(self, chiave):
        """Inserisce un nuovo nodo con chiave e se la chiave è gia presente la inserisce in base ad un flag booleano"""
        nuovo = Node(chiave)
        corrente = self.radice
        padre = None
        self.n += 1
        vai_a_sinistra = False
        if self.radice is None:
            self.radice = nuovo
            return
        
        while corrente is not None:
            padre = corrente
            
            if nuovo.chiave < corrente.chiave:
                vai_a_sinistra = True
            elif nuovo.chiave > corrente.chiave:
                vai_a_sinistra = False
            else:
                vai_a_sinistra = corrente.dupl
                corrente.change()
                
            if vai_a_sinistra:
                corrente = corrente.sx
            else:
                corrente = corrente.dx
            
        nuovo.p = padre
        if vai_a_sinistra:
            padre.sx = nuovo
        else:
            padre.dx = nuovo

    def cerca_tutte(self, chiave):
        """Restituisce il numero totale di occorrenze della chiave."""
        occorrenze = 0
        da_controllare = []
        if self.radice is not None:
            da_controllare.append(self.radice)
    
        while len(da_controllare) > 0:
            nodo = da_controllare.pop()
            if nodo.chiave == chiave:
                occorrenze += 1
            if chiave <= nodo.chiave and nodo.sx is not None:
                da_controllare.append(nodo.sx)
            if chiave >= nodo.chiave and nodo.dx is not None:
                da_controllare.append(nodo.dx)
    
        return occorrenze

    def delete(self, chiave):
        """Elimina UNA occorrenza della chiave. Restituisce True se eliminata."""
        parent = None
        cur = self.radice
        while cur is not None and cur.chiave != chiave:
            parent = cur
            cur = cur.sx if chiave < cur.chiave else cur.dx

        if cur is None:
            return False

        if cur.sx is not None and cur.dx is not None:
            succ = libs.successore(cur)
            cur.chiave = succ.chiave
            cur.dupl = succ.dupl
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
        t.insert(random.randint(0,10))
        

    libs.inorder(t.radice)
    print(libs.altezza(t))
