import bcrypt
from DAO.UsuarioDAO import UsuarioDAO
from DTO.SessionUsuario import SessionUsuario


class Auth_Service:
	@staticmethod
	def login(email, contrasena_hash):
		dao = UsuarioDAO()

		usuario_db = dao.obtener_usuario_por_email(email)

		if usuario_db and bcrypt.checkpw(contrasena_hash.encode('utf-8'), usuario_db['contrasena_hash'].encode('utf-8')):
			return SessionUsuario(
				id_usuario = usuario_db['id_usuario'],
				nombre = usuario_db['nombre'],
				email = usuario_db['email'],
				rol = usuario_db['rol']
				)
		else:
			return None