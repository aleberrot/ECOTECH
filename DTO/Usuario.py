from datetime import date

class Usuario:
    def __init__(self, id_empleado:int, nombre:str, email:str, contrasena_hash: str, fecha_creacion: date, rol: str):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.email = email
        self.contrasena_hash = contrasena_hash
        self.rol = rol
        self.fecha_creacion = fecha_creacion
