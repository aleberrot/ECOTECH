from datetime import date

class RegistroTiempo:
	def __init__(self, id_registro: int, fecha: date, horas: int, descripcion: str, id_empleado: int, id_proyecto: int):
		self. id_registro = id_registro
		self.fecha = fecha
		self.horas = horas
		self.descripcion = descripcion
		self.id_empleado = id_empleado
		self.id_proyecto = id_proyecto
