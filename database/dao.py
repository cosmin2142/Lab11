from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    from database.DB_connect import DBConnect
    from model.bonifico import Bonifico

    class DAO:
        """
            Implementare tutte le funzioni necessarie a interrogare il database.
            """

        @staticmethod
        def getBonifici():
            cnx = DBConnect.get_connection()
            result = []

            if cnx is None:
                print("❌ Errore di connessione al database.")
                return None

            cursor = cnx.cursor(dictionary=True)
            query = """ SELECT id,
                    id_banca,
                    codice_operazione,
                    id_filiale_origine,
                    id_filiale_destinazione,
                    data_disposizione,
                    commissione,
                    data_accredito,
                    importo
                    FROM bonifico"""
            try:
                cursor.execute(query)
                rows = cursor.fetchall()
                for row in rows:
                    bonifico = Bonifico(
                        id=row["id"],
                        id_banca=row["id_banca"],
                        codice_operazione=row["codice_operazione"],
                        id_filiale_origine=row["id_filiale_origine"],
                        id_filiale_destinazione=row["id_filiale_destinazione"],
                        data_disposizione=row["data_disposizione"],
                        commissione=row["commissione"],
                        data_accredito=row["data_accredito"],
                        importo=float(row["importo"]),
                    )
                    result.append(bonifico)
            except Exception as e:
                print(f"Errore durante la query getBonifici: {e}")
                result = None
            finally:
                cursor.close()
                cnx.close()

            return result


