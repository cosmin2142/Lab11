import datetime
from dataclasses import dataclass


@dataclass
class Tratta:
    id:int
    id_stazione1:int
    id_stazione2:int
    distanza:int
    tipo: str
    durata:datetime.time
    anno:int

    def __eq__(self, other):
        return isinstance(other, Tratta) and self.id == other.id

    def __str__(self):
        return f"{self.id} {self.id_stazione1} {self.id_stazione2}"

    def __repr__(self):
        return f"{self.id}"