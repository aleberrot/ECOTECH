from DAO.conexion import Conexion
from DTO.Empleado import Empleado
from typing import List

class EmpleadoDAO:
    def crear(self, empleado_dto: Empleado):
        conn = Conexion.obtener_conexion()
        try:
            with conn.cursor() as cursor:
                # 1. Insertar en usuario
                cursor.execute("""
                    INSERT INTO usuario (nombre, email, contrasena_hash, rol)
                    VALUES (%s, %s, %s, %s)
                """, (empleado_dto.nombre, empleado_dto.email, empleado_dto.contrasena_hash, empleado_dto.rol))
                id_usuario = cursor.lastrowid

                # 2. Insertar en empleado
                cursor.execute("""
                    INSERT INTO empleado (id_empleado, direccion, telefono, fecha_inicio, salario_cifrado, departamento_id)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (id_usuario, empleado_dto.direccion, empleado_dto.telefono,
                      empleado_dto.fecha_creacion, empleado_dto.salario_cifrado,
                      empleado_dto.departamento_id))
                conn.commit()
                return id_usuario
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
                cursor.execute("""
                    SELECT u.id_usuario, u.nombre, u.email, u.contrasena_hash, u.fecha_creacion, u.rol,
                           e.direccion, e.telefono, e.salario_cifrado , e.departamento_id
                    FROM usuario u
                    JOIN empleado e ON u.id_usuario = e.id_empleado
                    WHERE u.rol = 'EMPLEADO' || u.rol = 'ADMIN'
                """)
                filas = cursor.fetchall()
                #return [Empleado(**f) for f in filas]
                return filas
        finally:
            Conexion.cerrar_conexion(conn)

    def obtener_por_id(self, id_empleado):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT u.id_usuario, u.nombre, u.email, u.contrasena_hash,
                           e.direccion, e.telefono, e.fecha_inicio, e.salario_cifrado, e.departamento_id
                    FROM usuario u
                    JOIN empleado e ON u.id_usuario = e.id_empleado
                    WHERE u.id_usuario = %s
                """, (id_empleado,))
                f = cursor.fetchone()
                return Empleado(**f) if f else None
        finally:
            Conexion.cerrar_conexion(conn)

    def actualizar(self, empleado_dto: Empleado):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                # Actualizar usuario
                cursor.execute("""
                    UPDATE usuario SET nombre = %s, email = %s WHERE id_usuario = %s
                """, (empleado_dto.nombre, empleado_dto.email, empleado_dto.id_empleado))

                # Actualizar empleado
                cursor.execute("""
                    UPDATE empleado 
                    SET direccion = %s, telefono = %s, fecha_inicio = %s, 
                        salario_cifrado = %s, departamento_id = %s
                    WHERE id_empleado = %s
                """, (empleado_dto.direccion, empleado_dto.telefono,
                      empleado_dto.fecha_creacion, empleado_dto.salario_cifrado,
                      empleado_dto.departamento_id, empleado_dto.id_empleado))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)

    def eliminar(self, id_empleado):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                # Al eliminar de usuario, se elimina en cascada en empleado
                cursor.execute("DELETE FROM usuario WHERE id_usuario = %s", (id_empleado,))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            if conn:
                conn.rollback()
            raise e
        finally:
            Conexion.cerrar_conexion(conn)