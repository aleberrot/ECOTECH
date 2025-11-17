# ui/menu_departamentos.py
from DAO.DepartamentoDAO import DepartamentoDAO
from DTO.Departamento import Departamento

class MenuDepartamentos:
    def __init__(self):
        self.dao = DepartamentoDAO()

    def mostrar(self):
        while True:
            print("\n--- 🏢 Gestión de Departamentos ---")
            print("1. Crear departamento")
            print("2. Listar departamentos")
            print("3. Actualizar departamento")
            print("4. Eliminar departamento")
            print("0. Volver")
            opcion = input("Opción: ").strip()

            if opcion == "1": self._crear()
            elif opcion == "2": self._listar()
            elif opcion == "3": self._actualizar()
            elif opcion == "4": self._eliminar()
            elif opcion == "0": break
            else: print("❌ Opción inválida.")

    def _crear(self):
        try:
            nombre = input("Nombre del departamento: ").strip()
            gerente_id = input("ID del gerente (opcional): ").strip()
            gerente_id = int(gerente_id) if gerente_id else None
            dto = Departamento(id_departamento=None, nombre=nombre, gerente_id=gerente_id)
            id_nuevo = self.dao.crear(dto)
            print(f"✅ Departamento creado con ID: {id_nuevo}")
        except Exception as e:
            print(f"❌ Error: {e}")

    def _listar(self):
        try:
            deps = self.dao.listar_todos()
            for d in deps:
                print(f"ID: {d.id_departamento} | {d.nombre} | Gerente ID: {d.gerente_id}")
        except Exception as e:
            print(f"❌ Error: {e}")

    def _actualizar(self):
        try:
            id_dep = int(input("ID: "))
            dep = self.dao.obtener_por_id(id_dep)
            if not dep:
                print("❌ No encontrado.")
                return
            dep.nombre = input(f"Nombre ({dep.nombre}): ").strip() or dep.nombre
            gerente = input(f"Gerente ID ({dep.gerente_id}): ").strip()
            dep.gerente_id = int(gerente) if gerente else dep.gerente_id
            if self.dao.actualizar(dep):
                print("✅ Actualizado.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def _eliminar(self):
        try:
            id_dep = int(input("ID a eliminar: "))
            if self.dao.eliminar(id_dep):
                print("✅ Eliminado.")
        except Exception as e:
            print(f"❌ Error: {e}")