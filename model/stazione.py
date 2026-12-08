from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: bool

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __repr__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __hash__(self):
        # Rende l'oggetto "hashable" basandosi sull'id univoco: è obbligatorio per poter inserire
        # oggetti Stazione come nodi dentro un grafo NetworkX (o come chiavi di un dizionario)
        return hash(self.id)