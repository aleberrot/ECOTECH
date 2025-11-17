# ui/menu_registro_tiempo.py
from DAO.RegistroTiempoDAO import RegistroTiempoDAO
from DTO.RegistroTiempo import RegistroTiempo

class MenuRegistroTiempo:
    def __init__(self):
        self.dao = RegistroTiempoDAO()

    def mostrar(self):
        while True:
            print("\n--- ⏱️ Registro de Tiempo ---")
            print("1. Registrar horas trabajadas")
            print("2. Ver registros por empleado")
            print("3. Ver registros por proyecto")
            print("0. Volver al menú principal")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self._crear()
            elif opcion == "2":
                self._listar_por_empleado()
            elif opcion == "3":
                self._listar_por_proyecto()
            elif opcion == "0":
                break
            else:
                print("❌ Opción inválida.")

    def _crear(self):
        try:
            print("\n--- 📝 Registrar Horas ---")
            id_empleado = int(input("ID del empleado: "))
            id_proyecto = int(input("ID del proyecto: "))
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            horas = float(input("Horas trabajadas: "))
            descripcion = input("Descripción de tareas: ").strip()

            dto = RegistroTiempo(
                id_registro=None,
                fecha=fecha,
                horas=horas,
                descripcion=descripcion,
                id_empleado=id_empleado,
                id_proyecto=id_proyecto
            )
            id_nuevo = self.dao.crear(dto)
            print(f"✅ Registro de tiempo creado con ID: {id_nuevo}")
        except ValueError:
            print("❌ Error: ID o horas deben ser números válidos.")
        except Exception as e:
            print(f"❌ Error al registrar horas: {e}")

    def _listar_por_empleado(self):
        try:
            emp_id = int(input("ID del empleado: "))
            registros = self.dao.listar_por_empleado(emp_id)
            if not registros:
                print("📭 No hay registros para este empleado.")
                return
            print(f"\n--- 📋 Registros del Empleado {emp_id} ---")
            for r in registros:
                print(f"Fecha: {r['fecha']} | {r['horas']}h | {r['descripcion']} | Proyecto: {r['proyecto_id']}")
        except Exception as e:
            print(f"❌ Error al listar registros: {e}")

    def _listar_por_proyecto(self):
        try:
            proy_id = int(input("ID del proyecto: "))
            registros = self.dao.listar_por_proyecto(proy_id)
            if not registros:
                print("📭 No hay registros para este proyecto.")
                return
            print(f"\n--- 📋 Registros del Proyecto {proy_id} ---")
            for r in registros:
                print(f"Fecha: {r['fecha']} | {r['horas']}h | Empleado: {r['empleado_id']} | {r['descripcion']}")
        except Exception as e:
            print(f"❌ Error al listar registros: {e}")