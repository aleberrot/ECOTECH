from datetime import date

class EmpleadoProyecto:
	def __init__(self, id_empleado: int, id_proyecto: int, fecha_asignacion: date):
		self.id_empleado = id_empleado
		self.id_proyecto = id_proyecto
		self.fecha_asignacion = fecha_asignacion