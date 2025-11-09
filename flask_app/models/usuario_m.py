import pymysql
from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+.[a-zA-Z]+$')

class Usuario:
    DB = "esquema_stargaze"

    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    # Guardar un nuevo registro
    @classmethod
    def save(cls, data):
        query = "INSERT INTO usuarios (nombre, apellido, email, password, created_at, updated_at) VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s, NOW(), NOW());"
        return connectToMySQL("esquema_stargaze").query_db(query, data)

    @classmethod
    def get_by_email(cls, email):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        result = connectToMySQL(cls.DB).query_db(query, {"email": email})
        if result:
            return cls(result[0])
        return None

    @staticmethod
    def validar_usuario( usuario ):
        is_valid = True
        if len(usuario['nombre']) < 3:
            flash("El nombre debe tener al menos 3 caracteres")
            is_valid = False
        if not EMAIL_REGEX.match(usuario['email']):
            flash("Correo electrónico no válido ")
            is_valid = False
        if len(usuario['password']) < 8:
            flash("La contraseña debe tener al menos 8 caracteres ")
            is_valid = False
        return is_valid

