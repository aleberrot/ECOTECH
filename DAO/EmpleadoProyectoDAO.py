from DAO.conexion import Conexion
from DTO.EmpleadoProyecto import EmpleadoProyecto
from typing import List


class EmpleadoProyectoDAO:
    def asignar(self, ep_dto: EmpleadoProyecto):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO empleado_proyecto (empleado_id, proyecto_id)
                    VALUES (%s, %s)
                """, (ep_dto.empleado_id, ep_dto.proyecto_id))
                conn.commit()
                return True
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def desasignar(self, empleado_id, proyecto_id):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM empleado_proyecto 
                    WHERE empleado_id = %s AND proyecto_id = %s
                """, (empleado_id, proyecto_id))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_proyectos_por_empleado(self, empleado_id):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT p.* FROM proyecto p
                    JOIN empleado_proyecto ep ON p.id_proyecto = ep.proyecto_id
                    WHERE ep.empleado_id = %s
                """, (empleado_id,))
                return cursor.fetchall()
        finally:
            Conexion.cerrar_conexion(conn)