from DAO.conexion import Conexion
from DTO.Proyecto import Proyecto
from typing import List


class ProyectoDAO:
    def crear(self, proyecto_dto: Proyecto):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO proyecto (nombre, descripcion, fecha_inicio, estado)
                    VALUES (%s, %s, %s, %s)
                """, (proyecto_dto.nombre, proyecto_dto.descripcion,
                      proyecto_dto.fecha_inicio, proyecto_dto.estado))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def listar_todos(self):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM proyecto")
                filas = cursor.fetchall()
                #return [Proyecto(**f) for f in filas]
                return filas
            
        finally:
            Conexion.cerrar_conexion(conn)

    def actualizar(self, proyecto_dto: Proyecto):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    UPDATE proyecto 
                    SET nombre = %s, descripcion = %s, fecha_inicio = %s, estado = %s
                    WHERE id_proyecto = %s
                """, (proyecto_dto.nombre, proyecto_dto.descripcion,
                      proyecto_dto.fecha_inicio, proyecto_dto.estado,
                      proyecto_dto.id_proyecto))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def eliminar(self, id_proyecto):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                # ON DELETE CASCADE eliminará registros de tiempo y asignaciones
                cursor.execute("DELETE FROM proyecto WHERE id_proyecto = %s", (id_proyecto,))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)