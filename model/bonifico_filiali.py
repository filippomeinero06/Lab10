from dataclasses import dataclass

@dataclass
class BonificoFiliale:
    h1: int
    h2: int
    importo_tot: float
    num_bonifici: int

    def get_valore_medio(self):
        return float(self.importo_tot / self.num_bonifici) if self.num_bonifici > 0 else 0


    def __str__(self):
        return f"{self.h1} {self.h2} {self.importo_tot} {self.num_bonifici}"

    def __hash__(self):
        return hash((self.h1, self.h2))