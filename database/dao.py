import mysql

from database.DB_connect import DBConnect
from model.banca import Banca

from model.bonifico import Bonifico
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_bonifici():
        connessione = DBConnect.get_connection()
        bonifici = {}

        if connessione is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = connessione.cursor(dictionary=True, buffered=True)
        query = """ SELECT * FROM bonifico"""
        try:
            cursor.execute(query)
            for riga in cursor:
                bonifico = Bonifico(
                                    id = riga["id"],
                                    id_banca = riga["id_banca"],
                                    codice_operazione = riga["codice_operazione"],
                                    id_filiale_origine = riga["id_filiale_origine"],
                                    id_filiale_destinazione = riga["id_filiale_destinazione"],
                                    data_disposizione = riga["data_disposizione"],
                                    commissione = riga["commissione"],
                                    data_accredito = riga["data_accredito"],
                                    importo = riga["importo"],
                                    )
                bonifici[bonifico.id] = bonifico
        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            bonifici = None
        finally:
            cursor.close()
            connessione.close()
        return bonifici

    @staticmethod
    def get_filiali():
        connessione = DBConnect.get_connection()
        filiali = {}
        if connessione is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = connessione.cursor(dictionary=True, buffered=True)
        query = """ SELECT * FROM filiale"""
        try:
            cursor.execute(query)
            for riga in cursor:
                filiale = Filiale(
                    id = riga["id"],
                    codice = riga["codice"],
                    nome = riga["nome"],
                    citta = riga["citta"],
                    provincia = riga["provincia"],
                    latitudine = riga["latitudine"],
                    longitudine = riga["longitudine"]
                    )
                filiali[filiale.id] = filiale

        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            filiali = None
        finally:
            cursor.close()
            connessione.close()

        return filiali
    @staticmethod
    def get_banche():
        connessione = DBConnect.get_connection()
        banche = {}
        if connessione is None:
            print("❌ Errore di connessione al database.")
            return None
        cursor = connessione.cursor(dictionary=True, buffered=True)
        query = """ SELECT * FROM banca"""

        try:
            cursor.execute(query)
            for riga in cursor:
                banca = Banca(
                            id = riga['id'],
                            codice = riga['codice'],
                            nome = riga["nome"],
                            )
                banche[banca.id] = banca

        except Exception as e:
            print(f"Errore durante la query get_escursioni: {e}")
            banche = None
        finally:
            cursor.close()
            connessione.close()

        return banche