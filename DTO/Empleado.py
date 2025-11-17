from DTO.Usuario import Usuario
from datetime import date

class Empleado(Usuario):
    def __init__(self, id_usuario:int, nombre: str, email: str, rol:str, direccion: str, telefono: str, salario_cifrado: int, departamento_id: int, contrasena_hash: str, fecha_creacion: date):
        super().__init__(id_usuario, nombre, email, contrasena_hash, fecha_creacion, rol)
        self.direccion = direccion
        self.salario_cifrado = salario_cifrado
        self.departamento_id = departamento_id
        self.telefono = telefono
        

