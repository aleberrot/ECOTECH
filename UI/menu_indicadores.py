from SERVICIO.api_indicadores_service import ApiIndicadoresService
from DAO.IndicadorEconomicoDAO import IndicadorEconomicoDAO

class MenuIndicadores:
    def __init__(self, usuario_actual):
        self.usuario_actual = usuario_actual
        self.ultimo_valor_consultado = None
        self.dao = IndicadorEconomicoDAO() 

    def mostrar(self):
        while True:
            print("\n--- 📈 Consulta de Indicadores Económicos ---")
            print("1. Consultar valor de un indicador en una fecha específica")
            print("2. Consultar último valor de un indicador")
            print("3. Guardar valor consultado en la base de datos")
            print("4. Guardar último valor consultado")
            print("5. Mostrar valores guardados")
            print("0. Volver al menú principal")
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self._consultar_valor_fecha()
            elif opcion == "2":
                self._consultar_ultimo_valor()
            elif opcion == "3":
                self._guardar_valor_manual()
            elif opcion == "4":
                self._guardar_ultimo_valor_consultado()
            elif opcion == "5":
                self._listar_registros_usuario()
            elif opcion == "0":
                break
            else:
                print("❌ Opción inválida.")

    def _consultar_valor_fecha(self):
        fecha = input("Ingrese la fecha (YYYY-MM-DD): ").strip()
        indicador = input("Ingrese el código del indicador (uf, ivp, ipc, utm, dolar, euro): ").strip().lower()

        resultado = ApiIndicadoresService.obtener_indicador_por_fecha(indicador, fecha)
        if resultado is not None: 
            valor = ApiIndicadoresService.extraer_valor_indicador_objeto(resultado)
            fecha_valor = ApiIndicadoresService.extraer_fecha_indicador_objeto(resultado)
            if valor is not None:
                print(f"✅ Valor de {indicador.upper()} en {fecha_valor}: {valor}")
            else:
                print(f"❌ No se encontró el indicador '{indicador}' para la fecha {fecha} o no está disponible.")
        else:
            print("❌ No se pudo obtener la información de la API o la fecha no es válida.")

    def _consultar_ultimo_valor(self):
        indicador = input("Ingrese el código del indicador (uf, ivp, ipc, utm, dolar, euro): ").strip().lower()

        resultado = ApiIndicadoresService.obtener_ultimo_valor_indicador(indicador)
        if resultado is not None: 
            self.ultimo_valor_consultado = resultado
            valor = ApiIndicadoresService.extraer_valor_indicador_objeto(resultado)
            fecha_valor = ApiIndicadoresService.extraer_fecha_indicador_objeto(resultado)
            if valor is not None:
                print(f"✅ Último valor de {indicador.upper()} en {fecha_valor}: {valor}")
            else:
                print(f"❌ No se encontró el último valor del indicador '{indicador}' o no está disponible.")
        else:
            print("❌ No se pudo obtener la información de la API.")

    def _guardar_valor_manual(self):
        # Opción para ingresar manualmente si se desea guardar un valor previamente consultado
        # o si se quiere forzar un guardado con valores específicos.
        print("Ingrese los datos para guardar manualmente:")
        nombre = input("Nombre del indicador (UF, DOLAR, etc.): ").strip().upper()
        fecha = input("Fecha del indicador (YYYY-MM-DD): ").strip()
        try:
            valor = float(input("Valor del indicador: "))
        except ValueError:
            print("❌ Valor inválido. Debe ser un número.")
            return

        id_guardado = ApiIndicadoresService.guardar_en_bd(nombre, fecha, valor, self.usuario_actual.id_usuario)
        if id_guardado:
            print(f"💾 Valor de {nombre} en {fecha} guardado en la base de datos con ID {id_guardado}.")
        else:
            print("❌ No se pudo guardar el valor en la base de datos.")

    def _guardar_ultimo_valor_consultado(self):
        if self.ultimo_valor_consultado:
            try:
                id_guardado = ApiIndicadoresService.guardar_en_bd(self.ultimo_valor_consultado['nombre'], self.ultimo_valor_consultado['fecha'], self.ultimo_valor_consultado['valor'], self.usuario_actual.id_usuario)
                if id_guardado:
                    print(f"💾 Valor de {self.ultimo_valor_consultado['nombre']} en {self.ultimo_valor_consultado['fecha']} guardado en la base de datos con ID {id_guardado}.")
            except Exception as e:
                print(f"❌ Ha ocurrido un error: {e} ")
        else: 
            print("❌ No se pudo obtener el valor consultado previamente")

    def _listar_registros_usuario(self):
        """
        Lista los indicadores guardados por el usuario actual.
        """
        print(f"\n--- 📋 Indicadores guardados por {self.usuario_actual.nombre} ---")
        try:
            registros = self.dao.listar_registros_por_usuario(self.usuario_actual.id_usuario)

            if not registros:
                print("📭 No has guardado ningún indicador aún.")
                return

            print(f"{'ID':<5} {'Indicador':<15} {'Fecha Valor':<12} {'Valor':<15} {'Fecha Consulta':<20} {'Proveedor':<15}")
            print("-" * 90)
            for r in registros:
                print(f"{r.id_registro:<5} {r.nombre_indicador:<15} {r.fecha_indicador:<12} {r.valor:<15.2f} {r.fecha_consulta:<20} {r.proveedor:<15}")

        except Exception as e:
            print(f"❌ Error al listar registros: {e}")
