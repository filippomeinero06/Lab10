from matplotlib.collections import Collection

from database.dao import DAO
import networkx as nx

from model.bonifico_filiali import BonificoFiliale


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None

        self._dizionario_nodi = {}
        self.popola_nodes() # Popolo la lista e il dizionario di nodi (filiali)

        self._bonifici_filiale = None

        self.G = nx.Graph()



    def popola_nodes(self):
        if self._nodes is None:
            self._nodes = DAO.get_filiali()

        for filiale in self._nodes:
            self._dizionario_nodi[filiale.id] = filiale


    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()  # Svuoto il grafo prima di popolarlo

        self.G.add_nodes_from(self._nodes)  # Aggiungo i nodi

        # Mi restituisce una lista di oggetti BonificoFiliale
        if self._bonifici_filiale is None:
            self._bonifici_filiale = DAO.get_bonifici()

        for edge in self._bonifici_filiale:
            w = edge.get_valore_medio()
            h1_object = self._dizionario_nodi[edge.h1]
            h2_object = self._dizionario_nodi[edge.h2]
            if w >= threshold:
                self.G.add_edge(h1_object, h2_object, weight=w)

    def costruisci_grafo_with_simple_SQL(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()  # Svuoto il grafo prima di popolarlo

        self.G.add_nodes_from(self._nodes)  # Aggiungo i nodi

        bonifici = DAO.get_bonifici_with_simple_SQL()

        self._bonifici_filiale = self._crea_collegamenti(bonifici)

        for edge in self._bonifici_filiale:
            w = edge.get_valore_medio()
            h1_object = self._dizionario_nodi[edge.h1]
            h2_object = self._dizionario_nodi[edge.h2]
            if w >= threshold:
                self.G.add_edge(h1_object, h2_object, weight=w)



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)  # data=True per avere le componenti separate (le due filiali e il peso)


    def _crea_collegamenti(self, bonifici):
        collegamenti = []
        for bonifico in bonifici:
            origine = bonifico.id_filiale_origine
            destinazione = bonifico.id_filiale_destinazione

            trovato = None
            for collegamento in collegamenti:
                stessa_destinazione = collegamento.h1 == origine and collegamento.h2 == destinazione    # Restituisce True o False
                direzione_opposta = collegamento.h1 == destinazione and collegamento.h2 == origine

                if stessa_destinazione or direzione_opposta:
                    trovato = collegamento

            if trovato is not None:
                trovato.importo_tot += bonifico.importo
                trovato.num_bonifici += 1
            else:
                collegamenti.append(BonificoFiliale(origine, destinazione, bonifico.importo, 1))
        return collegamenti
