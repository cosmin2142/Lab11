import datetime
from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: str
    attiva: bool

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __str__(self):
        return f"{self.id} {self.nome}"

    def __repr__(self):
        return f"{self.id}"