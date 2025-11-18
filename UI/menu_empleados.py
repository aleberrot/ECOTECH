# ui/menu_empleados.py
from DAO.EmpleadoDAO import EmpleadoDAO
from DTO.Empleado import Empleado
import bcrypt
from SERVICIO.Cifrado import CifradoService
import getpass


class MenuEmpleados:
    def __init__(self):
        self.dao = EmpleadoDAO()

    def mostrar(self):
        while True:
            print("\n--- 👤 Gestión de Empleados ---")
            print("1. Registrar nuevo empleado")
            print("2. Listar todos los empleados")
            print("3. Actualizar empleado")
            print("4. Eliminar empleado")
            print("0. Volver al menú principal")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self._crear()
            elif opcion == "2":
                self._listar()
            elif opcion == "3":
                self._actualizar()
            elif opcion == "4":
                self._eliminar()
            elif opcion == "0":
                break
            else:
                print("❌ Opción inválida.")

    def _crear(self):
        try:
            print("\n--- 📝 Registro de Empleado ---")
            nombre = input("Nombre: ").strip()
            email = input("Email: ").strip()

            contrasena = getpass.getpass("Contraseña: ").strip()
            direccion = input("Dirección: ").strip()
            telefono = input("Teléfono: ").strip()
            fecha_creacion = input("Fecha de creacion (YYYY-MM-DD): ").strip()
            salario = input("Salario (se cifrará): ").strip()
            rol = input("Ingrese su rol: (ADMIN/EMPLEADO) ").strip()
            depto_id = input("ID del Departamento (deje vacío si no aplica): ").strip()
            depto_id = int(depto_id) if depto_id else None

            hash_pass = bcrypt.hashpw(contrasena.encode(), bcrypt.gensalt()).decode()
            salario_cifrado = CifradoService.cifrar_dato(str(salario))

            # Validar rol
            rol_db = rol if rol.upper() in ['ADMIN', 'EMPLEADO'] else 'EMPLEADO'

            dto = Empleado(
                id_usuario=None, rol=rol_db,
                nombre=nombre, email=email, contrasena_hash=hash_pass,
                direccion=direccion, telefono=telefono, fecha_creacion=fecha_creacion,
                salario_cifrado=salario_cifrado, departamento_id=depto_id
            )
            id_nuevo = self.dao.crear(dto)
            print(f"✅ Empleado creado con ID: {id_nuevo}")
        except Exception as e:
            print(f"❌ Error al crear empleado: {e}")

    def _listar(self):
        try:
            empleados = self.dao.listar_todos()
            if not empleados:
                print("📭 No hay empleados registrados.")
                return
            print("\n--- 📋 Lista de Empleados ---")
            for e in empleados:
                print(f"ID: {e['id_usuario']} | {e['nombre']} | {e['email']} | Depto: {e['departamento_id']}")
        except Exception as e:
            print(f"❌ Error al listar empleados: {e}")

    def _actualizar(self):
        try:
            id_emp = int(input("ID del empleado a actualizar: "))
            emp = self.dao.obtener_por_id(id_emp)
            if not emp:
                print("❌ Empleado no encontrado.")
                return

            print(f"Actualizando: {emp.nombre}")
            emp.nombre = input(f"Nombre ({emp.nombre}): ").strip() or emp.nombre
            emp.email = input(f"Email ({emp.email}): ").strip() or emp.email
            emp.direccion = input(f"Dirección ({emp.direccion}): ").strip() or emp.direccion
            depto = input(f"ID Departamento ({emp.departamento_id}): ").strip()
            emp.departamento_id = int(depto) if depto else emp.departamento_id

            if self.dao.actualizar(emp):
                print("✅ Empleado actualizado.")
            else:
                print("❌ No se pudo actualizar.")
        except Exception as e:
            print(f"❌ Error al actualizar: {e}")

    def _eliminar(self):
        try:
            id_emp = int(input("ID del empleado a eliminar: "))
            if self.dao.eliminar(id_emp):
                print("✅ Empleado eliminado.")
            else:
                print("❌ Empleado no encontrado.")
        except Exception as e:
            print(f"❌ Error al eliminar: {e}")