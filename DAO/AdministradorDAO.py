from DAO.conexion import Conexion
from DTO.Administrador import Administrador
from typing import List

class AdministradorDAO:
    def crear(self, admin_dto: Administrador):
        conn = None
        try:
            conn = Conexion.obtener_conexion()
            with conn.cursor() as cursor:
                cursor.execute("""
                    INSERT INTO usuario (nombre, email, contrasena_hash, rol)
                    VALUES (%s, %s, %s, 'ADMIN')
                """, (admin_dto.nombre, admin_dto.email, admin_dto.contrasena_hash))
                id_admin = cursor.lastrowid

                cursor.execute("""
                    INSERT INTO administrador (id_administrador) VALUES (%s)
                """, (id_admin,))
                conn.commit()
                return id_admin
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
                    SELECT u.id_usuario, u.nombre, u.email, u.contrasena_hash
                    FROM usuario u
                    JOIN administrador a ON u.id_usuario = a.id_administrador
                    WHERE u.rol = 'ADMIN'
                """)
                filas = cursor.fetchall()
                return [Administrador(
                    id_administrador=f['id_usuario'],
                    nombre=f['nombre'],
                    email=f['email'],
                    contrasena_hash=f['contrasena_hash']
                ) for f in filas]
        finally:
            Conexion.cerrar_conexion(conn)