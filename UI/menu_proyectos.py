# ui/menu_proyectos.py
from DAO.ProyectoDAO import ProyectoDAO
from DTO.Proyecto import Proyecto

class MenuProyectos:
    def __init__(self):
        self.dao = ProyectoDAO()

    def mostrar(self):
        while True:
            print("\n--- 📁 Gestión de Proyectos ---")
            print("1. Crear proyecto")
            print("2. Listar proyectos")
            print("3. Actualizar proyecto")
            print("4. Eliminar proyecto")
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
            print("\n--- 📝 Crear Proyecto ---")
            nombre = input("Nombre del proyecto: ").strip()
            descripcion = input("Descripción: ").strip()
            fecha_inicio = input("Fecha de inicio (YYYY-MM-DD): ").strip()
            estado = input("Estado (por defecto 'ACTIVO'): ").strip() or "ACTIVO"

            dto = Proyecto(
                id_proyecto=None,
                nombre=nombre,
                descripcion=descripcion,
                fecha_inicio=fecha_inicio,
                estado=estado
            )
            id_nuevo = self.dao.crear(dto)
            print(f"✅ Proyecto creado con ID: {id_nuevo}")
        except Exception as e:
            print(f"❌ Error al crear proyecto: {e}")

    def _listar(self):
        try:
            proyectos = self.dao.listar_todos()
            if not proyectos:
                print("📭 No hay proyectos registrados.")
                return
            print("\n--- 📋 Lista de Proyectos ---")
            for p in proyectos:
                print(f"ID: {p['id_proyecto']} | {p['nombre']} | Estado: {p['estado']}\nDescripcion: {p['descripcion']}")
        except Exception as e:
            print(f"❌ Error al listar proyectos: {e}")

    def _actualizar(self):
        try:
            id_proy = int(input("ID del proyecto a actualizar: "))
            proy = self.dao.obtener_por_id(id_proy)
            if not proy:
                print("❌ Proyecto no encontrado.")
                return

            proy.nombre = input(f"Nombre ({proy.nombre}): ").strip() or proy.nombre
            proy.descripcion = input(f"Descripción ({proy.descripcion}): ").strip() or proy.descripcion
            proy.fecha_inicio = input(f"Fecha inicio ({proy.fecha_inicio}): ").strip() or proy.fecha_inicio
            proy.estado = input(f"Estado ({proy.estado}): ").strip() or proy.estado

            if self.dao.actualizar(proy):
                print("✅ Proyecto actualizado.")
            else:
                print("❌ No se pudo actualizar.")
        except Exception as e:
            print(f"❌ Error al actualizar: {e}")

    def _eliminar(self):
        try:
            id_proy = int(input("ID del proyecto a eliminar: "))
            if self.dao.eliminar(id_proy):
                print("✅ Proyecto eliminado.")
            else:
                print("❌ Proyecto no encontrado.")
        except Exception as e:
            print(f"❌ Error al eliminar: {e}")