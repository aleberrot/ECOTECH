class IndicadorEconomico:
    def __init__(self, id_registro=None, nombre_indicador=None, fecha_indicador=None,
                 valor=None, fecha_consulta=None, usuario_consulta_id=None, proveedor=None):
        self.id_registro = id_registro
        self.nombre_indicador = nombre_indicador
        self.fecha_indicador = fecha_indicador
        self.valor = valor
        self.fecha_consulta = fecha_consulta
        self.usuario_consulta_id = usuario_consulta_id
        self.proveedor = proveedor