import Usuario

class Administrador(Usuario):
	def __init__(self,id_usuario:int, nombre:str, email:str, telefono: str, contrasena_hash: str, fecha_creacion: date):
		super().__init__(id_usuario, nombre, email, telefono, contrasena_hash, fecha_creacion)