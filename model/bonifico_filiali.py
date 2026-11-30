from dataclasses import dataclass

@dataclass
class BonificoFiliale:
    id_filiale_origine: int
    id_filiale_destinazione: int
    importo_tot: float
    num_bonifici: int


    def __str__(self):
        return f"{self.id_filiale_origine} {self.id_filiale_destinazione} {self.importo_tot} {self.num_bonifici}"

    def __hash__(self):
        return hash((self.id_filiale_origine, self.id_filiale_destinazione))