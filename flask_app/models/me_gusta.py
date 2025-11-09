from flask_app.config.mysqlconnection import connectToMySQL

class Me_gusta:
    DB = "esquema_stargaze"

    @classmethod
    def agregar_like(cls, data):
        query = """
            INSERT INTO me_gustas (usuario_id, publicacion_id, created_at, updated_at)
            VALUES (%(usuario_id)s, %(publicacion_id)s, NOW(), NOW());
        """
        return connectToMySQL(cls.DB).query_db(query, data)

    @classmethod
    def usuario_dio_like(cls, data):
        query = "SELECT * FROM me_gustas WHERE usuario_id = %(usuario_id)s AND publicacion_id = %(publicacion_id)s;"
        result = connectToMySQL(cls.DB).query_db(query, data)
        if not result or result == False:
            return False
        return len(result) > 0

    @classmethod
    def contar_likes(cls, data):
        query = "SELECT COUNT(*) AS total FROM me_gustas WHERE publicacion_id = %(publicacion_id)s;"
        result = connectToMySQL(cls.DB).query_db(query, data)
        return result[0]['total'] if result else 0
