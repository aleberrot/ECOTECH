from DAO.conexion import Conexion
from DTO.Usuario import Usuario
from typing import List

class UsuarioDAO:
	def crear_usuario(self, usuario: Usuario) -> int:
		conn = Conexion.obtener_conexion()

		try:
			with conn.cursor() as cursor:
				sql = """INSERT INTO usuario(id_usuario, nombre, email, contrasena_hash, fecha_creacion, rol)
				VALUES(%s, %s, %s, %s, %s, %s);
				"""
				values = (usuario.id_usuario, usuario.nombre, usuario.email, usuario.contrasena_hash, usuario.fecha_creacion, usuario.rol)

				cursor.execute(sql, values)

				conn.commit()
				print("Usuario agregado correctamente!")
				return 0

		except Exception as e:
			print(f"Ha ocurrido un error: {e}")
			conn.rollback()

		finally:
			conn.close()
	def listar_usuario_por_id(self, id_usuario: int) -> Usuario:
		conn = Conexion.obtener_conexion() 

		try:
			with conn.cursor() as cursor:
				sql: str = """
				SELECT * FROM usuario WHERE id_usuario = %s;
				"""
				values: tuple = (id_usuario ,)

				cursor.execute(sql, values)
				usuario_db: Usuario =  cursor.fetchone()

				print(usuario_db)
				return usuario_db
		except Exception as e:
			print(f"Ha ocurrido un error: {e}")

		finally:
			conn.close()

	def listar_usuarios(self) -> List['Usuario']:
	    conn = Conexion.obtener_conexion()
	    try:
	    	with conn.cursor() as cursor:
	    		cursor.execute("SELECT * FROM usuario")
	    		filas = cursor.fetchall()
	    		return [Usuario(
                    id_usuario=f['id_usuario'],
                    nombre=f['nombre'],
                    email=f['email'],
                    contrasena_hash=f['contrasena_hash'],
                    rol=f['rol']
                ) for f in filas]
	    except Exception as e:
	    	print(f"Ha ocurrido un error: {e}")
	    finally:
	    	Conexion.cerrar_conexion(conn)


	def actualizar_usuario(self, id_usuario: int, nuevo_usuario: Usuario) -> Usuario:
		...
	def eliminar_usuario(self, id_usuario: int)-> int:
		conn = Conexion.obtener_conexion()
		try:
			with conn.cursor() as cursor:
				cursor.execute("DELETE FROM usuario WHERE id_usuario = %s", (id_usuario,))
				conn.commit()
				return cursor.rowcount > 0
		except Exception as e:
			if conn:
				conn.rollback()
				print(f"Ha ocurrido un error: {e}")
		finally:
			Conexion.cerrar_conexion(conn)

	def obtener_usuario_por_email(self, email):
		conn = Conexion.obtener_conexion()
		try:
			with conn.cursor() as cursor:
				cursor.execute("SELECT * FROM usuario WHERE email = %s", (email, ))
				usuario_db = cursor.fetchone()
				return usuario_db
		except Exception as e:
			print(f"Ha ocurrido un error: {e}")
		finally:
			Conexion.cerrar_conexion(conn)
