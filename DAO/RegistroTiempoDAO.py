from DAO.conexion import Conexion
from DTO.RegistroTiempo import RegistroTiempo
from typing import List

class RegistroTiempoDAO:
    def crear(self, rt_dto: RegistroTiempo):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO registro_tiempo (fecha, horas, descripcion, empleado_id, proyecto_id)
                    VALUES (%s, %s, %s, %s, %s)
                """, (rt_dto.fecha, rt_dto.horas, rt_dto.descripcion,
                      rt_dto.id_empleado, rt_dto.id_proyecto))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_por_empleado(self, empleado_id):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM registro_tiempo WHERE empleado_id = %s
                """, (empleado_id,))
                filas = cursor.fetchall()
                #return [RegistroTiempo(**f) for f in filas]
                return filas
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_por_proyecto(self, proyecto_id):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT * FROM registro_tiempo WHERE proyecto_id = %s
                """, (proyecto_id,))
                filas = cursor.fetchall()
                print(filas)
                return filas
                #return [RegistroTiempo(**f) for f in filas]
        finally:
            Conexion.cerrar_conexion(conn)