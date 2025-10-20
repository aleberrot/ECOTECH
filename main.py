
#from DAO.UsuarioDAO import UsuarioDAO
#from DTO.Usuario import Usuario
from UI.menu_principal import MenuPrincipal

def main():
	# id_usuario:int, nombre:str, email:str, contrasena_hash: str, fecha_creacion: date, rol: str
    #jhoset = Usuario(1, "Jhoset Daniel", "jhosetD@gmail.cl", "jhoset123", "2024-10-15", "EMPLEADO")
    #dao = UsuarioDAO()
    #dao.crear_usuario(jhoset)

    #dao.listar_usuario_por_id(1)
    try:
        MenuPrincipal().mostrar()
    except KeyboardInterrupt:
        print("\n👋 Sistema interrumpido por el usuario.")
    except Exception as e:
        print(f"\n💥 Error crítico: {e}")

if __name__ == "__main__":
    main()