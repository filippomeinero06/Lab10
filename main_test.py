from database.dao import DAO
from model.model import Model

filiali = DAO.get_filiali()
print(len(filiali))
print(filiali[22])

model = Model()
model.costruisci_grafo(300)
print(model.get_num_nodes())
print(model.get_num_edges())