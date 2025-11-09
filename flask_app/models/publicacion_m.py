from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re
from datetime import datetime

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+.[a-zA-Z]+$')

class Publicacion:
    DB = "esquema_stargaze"

    def __init__(self, data):
        self.id = data['id']
        self.nombre_estrella = data['nombre_estrella']
        self.fecha_encuentro = data['fecha_encuentro'].strftime('%Y-%m-%d') if data['fecha_encuentro'] else ''
        self.lugar_encuentro = data['lugar_encuentro']
        self.descripcion = data['descripcion']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.usuario_id = data['usuario_id']

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM publicaciones;"
        results = connectToMySQL(cls.DB).query_db(query)
        publicaciones = []
        for row in results:
            publicaciones.append(cls(row))
        return publicaciones
        
    
    @classmethod
    def save(cls, datos):
        query = "INSERT INTO publicaciones (nombre_estrella, fecha_encuentro, lugar_encuentro, descripcion, created_at, updated_at, usuario_id) VALUES (%(nombre_estrella)s, %(fecha_encuentro)s, %(lugar_encuentro)s, %(descripcion)s, NOW(), NOW(), %(usuario_id)s);"
        return connectToMySQL(cls.DB).query_db(query, datos)
        
    @classmethod
    def get_by_id(cls, data):
        query = "SELECT * FROM publicaciones WHERE id = %(id)s;"
        result = connectToMySQL(cls.DB).query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @classmethod
    def update(cls, datos):
        query = """UPDATE publicaciones 
                SET nombre_estrella = %(nombre_estrella)s,
                    fecha_encuentro = %(fecha_encuentro)s,
                    lugar_encuentro = %(lugar_encuentro)s,
                    descripcion = %(descripcion)s,
                    updated_at = NOW()
                WHERE id = %(id)s;"""
        return connectToMySQL(cls.DB).query_db(query, datos)
    
    @classmethod
    def eliminar(cls, data):
        # Primero borra los likes relacionados
        query_likes = "DELETE FROM me_gustas WHERE publicacion_id = %(id)s;"
        connectToMySQL(cls.DB).query_db(query_likes, data)

        # Luego borra la publicación
        query_pub = "DELETE FROM publicaciones WHERE id = %(id)s;"
        return connectToMySQL(cls.DB).query_db(query_pub, data)