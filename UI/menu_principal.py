# ui/menu_principal.py
from UI.menu_empleados import MenuEmpleados
from UI.menu_departamentos import MenuDepartamentos
from UI.menu_proyectos import MenuProyectos
from UI.menu_registro_tiempo import MenuRegistroTiempo

class MenuPrincipal:
    def mostrar(self):
        while True:
            print("\n=== 🌱 EcoTech Solutions - Sistema de Gestión ===")
            print("1. Gestión de Empleados")
            print("2. Gestión de Departamentos")
            print("3. Gestión de Proyectos")
            print("4. Registro de Tiempo")
            print("0. Salir")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                MenuEmpleados().mostrar()
            elif opcion == "2":
                MenuDepartamentos().mostrar()
            elif opcion == "3":
                MenuProyectos().mostrar()
            elif opcion == "4":
                MenuRegistroTiempo().mostrar()
            elif opcion == "0":
                print("👋 ¡Gracias por usar el sistema!")
                break
            else:
                print("❌ Opción inválida. Intente nuevamente.")