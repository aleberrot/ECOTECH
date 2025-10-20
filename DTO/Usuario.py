from datetime import date

class Usuario:
    def __init__(self, id_usuario:int, nombre:str, email:str, contrasena_hash: str, fecha_creacion: date, rol: str):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.email = email
        self.contrasena_hash = contrasena_hash
        self.rol = rol
        self.fecha_creacion = fecha_creacion
