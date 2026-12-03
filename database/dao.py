from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.bonifico_filiali import BonificoFiliale
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_filiali():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = "SELECT id, codice, nome, citta, provincia, latitudine, longitudine FROM filiale"
                cursor.execute(query)
                result = []
                for row in cursor:
                    filiale = Filiale(row["id"], row["codice"], row["nome"], row["citta"], row["provincia"], row["latitudine"], row["longitudine"])
                    result.append(filiale)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_bonifici():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS h1, GREATEST(id_filiale_origine, id_filiale_destinazione) AS h2, SUM(importo) AS importo_tot, COUNT(*) AS num_bonifici
                            FROM bonifico 
                            GROUP BY h1, h2
                            """
                cursor.execute(query)
                result = []
                for row in cursor:
                    bonifico_filiale = BonificoFiliale(row["h1"], row["h2"], row["importo_tot"], row["num_bonifici"])
                    result.append(bonifico_filiale)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()


    # Usiamo una query semplice e spostiamo la complessità nel model
    @staticmethod
    def get_bonifici_with_simple_SQL():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)

        query = "SELECT * FROM bonifico"
        cursor.execute(query)

        for row in cursor:
            bonifico = Bonifico(**row)
            result.append(bonifico)
        cursor.close()
        conn.close()
        return result

