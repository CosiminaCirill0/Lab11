from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_stazioni_by_anno(year: int) -> dict[int, Stazione]:
        """
        Restituisce il dizionario {id: Stazione} di tutte le stazioni collegate
        da almeno una tratta fino all'anno specificato.
        """
        conn = DBConnect.get_connection()
        stazioni = {}

        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT DISTINCT s.id, s.nome, s.localita, s.altitudine, s.binari, s.attiva
                    FROM stazione s, tratta t
                    WHERE t.anno <= %s AND (s.id = t.id_stazione1 OR s.id = t.id_stazione2)
                    ORDER BY s.id
                    """
        cursor.execute(query, (year,))

        for row in cursor:
            if stazioni.get(row["id"]) is None:
                stazioni[row["id"]] = Stazione(**row)

        cursor.close()
        conn.close()
        return stazioni

    @staticmethod
    def read_tratte_by_anno(year):
        """
        Restituisce tutte le tratte ferroviarie inaugurate fino all'anno specificato.
        """
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM tratta
                WHERE anno <= %s
                """
        cursor.execute(query, (year,))

        result = []
        for row in cursor:
            t = Tratta(**row)
            result.append(t)

        cursor.close()
        conn.close()
        return result


