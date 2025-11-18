# ui/menu_principal.py
from UI.menu_empleados import MenuEmpleados
from UI.menu_departamentos import MenuDepartamentos
from UI.menu_proyectos import MenuProyectos
from UI.menu_registro_tiempo import MenuRegistroTiempo
from UI.menu_indicadores import MenuIndicadores
from DAO.conexion import Conexion
from AUTH.auth_service import Auth_Service
import getpass

class MenuPrincipal:
    def __init__(self):
        self.usuario_actual = None
    def mostrar(self):
        while True:
            if not self.usuario_actual:
                self.login()
                if not self.usuario_actual:
                    continue
            print("\n=== 🌱 EcoTech Solutions - Sistema de Gestión ===")
            print("1. Gestión de Empleados")
            print("2. Gestión de Departamentos")
            print("3. Gestión de Proyectos")
            print("4. Registro de Tiempo")
            print("5. Consulta de Indicadores Económicos")
            print("0. Salir")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                if self.usuario_actual.es_admin():
                    MenuEmpleados().mostrar()
                else:
                    print("❌ No tienes permiso para gestionar empleados.")
            elif opcion == "2":
                MenuDepartamentos().mostrar()
            elif opcion == "3":
                MenuProyectos().mostrar()
            elif opcion == "4":
                if self.usuario_actual.es_admin():
                    MenuRegistroTiempo().mostrar()
                else: 
                    print("❌ No tienes permiso para gestionar empleados.")

            elif opcion == "5":
                MenuIndicadores(self.usuario_actual).mostrar()
            elif opcion == "0":
                print("👋 ¡Gracias por usar el sistema!")
                break
            else:
                print("❌ Opción inválida. Intente nuevamente.")

    def login(self):
        print("\n--- 🔐 Iniciar Sesión ---")
        email = input("Email: ").strip()
        contrasena = getpass.getpass("Contraseña: ").strip()

        usuario = Auth_Service().login(email, contrasena)
        if usuario:
            # Almaecenar sesión
            self.usuario_actual = usuario
            print(f"✅ Bienvenido, {self.usuario_actual.nombre} ({self.usuario_actual.rol})")

        else:
            print("❌ Credenciales Inválidas")
            self.usuario_actual = None