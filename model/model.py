from collections import deque
from datetime import datetime
import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._stazioni = None
        self._tratte = None
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        # Recupera dal DAO i nodi (stazioni) e gli archi (tratte) filtrati per anno
        self._stazioni = DAO.read_stazioni_by_anno(year)
        self._tratte = DAO.read_tratte_by_anno(year)

        # Svuota eventuali dati di un grafo costruito in precedenza
        self.G.clear()

        # Aggiungo i nodi (oggetti Stazione)
        self.G.add_nodes_from(self._stazioni.values())

        # Per ogni tratta, recupera i due oggetti Stazione corrispondenti agli id
        # e crea un arco non orientato tra loro nel grafo
        for t in self._tratte:
            s1 = self._stazioni.get(t.id_stazione1)
            s2 = self._stazioni.get(t.id_stazione2)
            if s1 is not None and s2 is not None:
                self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        tic = datetime.now()
        a = self.get_reachable_dfs_tree(start)
        print(f"DFS: {datetime.now() - tic} - {len(a)}")

        tic = datetime.now()
        b = self.get_reachable_bfs_tree(start)
        print(f"BFS: {datetime.now() - tic} - {len(b)}")

        tic = datetime.now()
        c = self.get_reachable_iterative(start)
        print(f"ITER: {datetime.now() - tic} - {len(c)}")

        tic = datetime.now()
        d = self.get_reachable_recursive(start)
        print(f"REC: {datetime.now() - tic} - {len(d)}")

        return a

    def get_reachable_dfs_tree(self, start):
        """Usa networkx.dfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale)."""
        tree = nx.dfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_bfs_tree(self, start):
        """Usa networkx.bfs_tree per ottenere i nodi raggiungibili (esclude il nodo iniziale)."""
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes)
        if start in nodes:
            nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        """Implementazione iterativa con deque che restituisce tutti i nodi raggiungibili."""
        visited = []
        to_be_visited = deque()

        visited.append(start)
        to_be_visited.extend(self.G.neighbors(start))

        while to_be_visited:
            temp = to_be_visited.popleft()
            visited.append(temp)

            neighbors = list(self.G.neighbors(temp))
            neighbors = [n for n in neighbors if n not in visited]
            neighbors = [n for n in neighbors if n not in to_be_visited]

            to_be_visited.extend(neighbors)

        if start in visited:
            visited.remove(start)
        return visited

    def get_reachable_recursive(self, start):
        """Versione ricorsiva (DFS) per ottenere i nodi raggiungibili."""
        visited = []
        self._recursive_visit(start, visited)
        if start in visited:
            visited.remove(start)
        return visited

    def _recursive_visit(self, node, visited):
        visited.append(node)
        for neigh in self.G.neighbors(node):
            if neigh not in visited:
                self._recursive_visit(neigh, visited)
