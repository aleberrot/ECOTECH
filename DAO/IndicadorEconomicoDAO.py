from DAO.conexion import Conexion
from DTO.IndicadorEconomico import IndicadorEconomico

class IndicadorEconomicoDAO:
    def guardar_registro(self, dto: IndicadorEconomico):
        conn = Conexion.obtener_conexion()
        try:
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO indicadores_economicos
                    (nombre_indicador, fecha_indicador, valor, usuario_consulta_id, proveedor)
                    VALUES (%s, %s, %s, %s, %s)
                """, (dto.nombre_indicador, dto.fecha_indicador, dto.valor,
                      dto.usuario_consulta_id, dto.proveedor))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            if conn:
                conn.rollback()
            print(f"Error al guardar indicador: {e}")
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_registros_por_usuario(self, usuario_id):
        """
        Lista todos los indicadores registrados por un usuario específico.
        """
        conn = Conexion.obtener_conexion()
        try:
            with conn.cursor() as cursor:
                # Consulta SQL que filtra por usuario_consulta_id
                sql = """
                    SELECT id_registro, nombre_indicador, fecha_indicador, valor,
                           fecha_consulta, usuario_consulta_id, proveedor
                    FROM indicadores_economicos
                    WHERE usuario_consulta_id = %s
                    ORDER BY fecha_consulta DESC, nombre_indicador -- Ordena por fecha (recientes primero) y nombre
                """
                cursor.execute(sql, (usuario_id,))
                filas = cursor.fetchall()
                # Mapea cada fila a un DTO
                return [IndicadorEconomico(
                    id_registro=f['id_registro'],
                    nombre_indicador=f['nombre_indicador'],
                    fecha_indicador=f['fecha_indicador'],
                    valor=f['valor'],
                    fecha_consulta=f['fecha_consulta'],
                    usuario_consulta_id=f['usuario_consulta_id'],
                    proveedor=f['proveedor']
                ) for f in filas]
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_todos_los_registros(self):
        """
        Lista todos los indicadores registrados.
        """
        conn = Conexion.obtener_conexion()
        try:
            with conn.cursor() as cursor:
                sql = """
                    SELECT id_registro, nombre_indicador, fecha_indicador, valor,
                           fecha_consulta, usuario_consulta_id, proveedor
                    FROM indicadores_economicos
                    ORDER BY fecha_consulta DESC, nombre_indicador
                """
                cursor.execute(sql)
                filas = cursor.fetchall()
                return [IndicadorEconomico(
                    id_registro=f['id_registro'],
                    nombre_indicador=f['nombre_indicador'],
                    fecha_indicador=f['fecha_indicador'],
                    valor=f['valor'],
                    fecha_consulta=f['fecha_consulta'],
                    usuario_consulta_id=f['usuario_consulta_id'],
                    proveedor=f['proveedor']
                ) for f in filas]
        finally:
            Conexion.cerrar_conexion(conn)
