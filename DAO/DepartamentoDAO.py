from DAO.conexion import Conexion
from DTO.Departamento import Departamento
from typing import List


class DepartamentoDAO:
    def crear(self, depto_dto: Departamento):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO departamento (nombre, gerente_id)
                    VALUES (%s, %s)
                """, (depto_dto.nombre, depto_dto.gerente_id))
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
                cursor.execute("SELECT * FROM departamento")
                filas = cursor.fetchall()
                return [Departamento(**f) for f in filas]
        finally:
            Conexion.cerrar_conexion(conn)

    def actualizar(self, depto_dto: Departamento):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    UPDATE departamento 
                    SET nombre = %s, gerente_id = %s 
                    WHERE id_departamento = %s
                """, (depto_dto.nombre, depto_dto.gerente_id, depto_dto.id_departamento))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def eliminar(self, id_departamento):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM departamento WHERE id_departamento = %s", (id_departamento,))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)