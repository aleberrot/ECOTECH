import requests
import json
from DTO.IndicadorEconomico import IndicadorEconomico
from DAO.IndicadorEconomicoDAO import IndicadorEconomicoDAO

class ApiIndicadoresService:
    BASE_URL = "https://findic.cl/api"

    @staticmethod
    def _parse_fecha(fecha_str):
        """Convierte YYYY-MM-DD a DD-MM-YYYY."""
        partes = fecha_str.split('-')
        if len(partes) != 3:
            print("❌ Formato de fecha inválido. Use YYYY-MM-DD.")
            return None
        return f"{partes[2]}-{partes[1]}-{partes[0]}"

    @staticmethod
    def obtener_indicador_por_fecha(codigo_indicador, fecha_str): # Ej: "uf", "2025-11-04"
        """
        Consulta la API para un indicador específico en una fecha específica.
        """
        fecha_formateada = ApiIndicadoresService._parse_fecha(fecha_str)
        if not fecha_formateada:
            return None
        url = f"{ApiIndicadoresService.BASE_URL}/{codigo_indicador}/{fecha_formateada}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            # La respuesta para una fecha específica puede tener 'serie' o no.
            # Si tiene 'serie', tomamos el primer valor (asumiendo que es la fecha solicitada)
            if 'serie' in data and data['serie']:
                # Si tiene serie, tomamos el primer valor (asumiendo que es la fecha solicitada)
                valor_obj = data['serie'][0]
                # Devolvemos un diccionario con el formato del indicador individual
                return {
                    "codigo": data.get("codigo"),
                    "nombre": data.get("nombre"),
                    "unidad_medida": data.get("unidad_medida"),
                    "fecha": valor_obj["fecha"],
                    "valor": float(valor_obj["valor"])
                }
            elif 'valor' in data: 
                # Si no tiene serie, es el formato directo del JSON de ejemplo
                return {
                    "codigo": data.get("codigo"),
                    "nombre": data.get("nombre"),
                    "unidad_medida": data.get("unidad_medida"),
                    "fecha": data.get("fecha"),
                    "valor": float(data["valor"])
                }
            else:
                print(f"⚠️ No se encontró valor para {codigo_indicador} en la fecha {fecha_str} (respuesta vacía).")
                return None

        except requests.exceptions.RequestException as e:
            print(f"Error al consumir la API para {codigo_indicador} en {fecha_str}: {e}")
            return None
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            print(f"Error al procesar respuesta de {codigo_indicador} en {fecha_str}: {e}")
            return None

    @staticmethod
    def obtener_ultimo_valor_indicador(codigo_indicador): # Ej: "uf"
        """
        Consulta la API para obtener el último valor disponible de un indicador.
        """
        url = f"{ApiIndicadoresService.BASE_URL}/{codigo_indicador}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            # La respuesta para un indicador general tiene 'serie'
            if 'serie' in data and data['serie']:
                # Tomamos el último valor de la serie (el más reciente)
                ultimo_valor_obj = data['serie'][-1]
                return {
                    "codigo": data.get("codigo"),
                    "nombre": data.get("nombre"),
                    "unidad_medida": data.get("unidad_medida"),
                    "fecha": ultimo_valor_obj["fecha"],
                    "valor": float(ultimo_valor_obj["valor"])
                }
            else:
                print(f"⚠️ No se encontró serie para {codigo_indicador} (respuesta vacía o sin serie).")
                return None

        except requests.exceptions.RequestException as e:
            print(f"Error al consumir la API para el último valor de {codigo_indicador}: {e}")
            return None
        except (json.JSONDecodeError, KeyError, ValueError, IndexError) as e:
            print(f"Error al procesar respuesta del último valor de {codigo_indicador}: {e}")
            return None

    # --- Métodos para extracción ---
    @staticmethod
    def extraer_valor_indicador_objeto(indicador_obj): # Ej: el objeto devuelto por las funciones anteriores
        """
        Extrae el valor de un indicador específico de un objeto ya parseado.
        """
        if not indicador_obj or not isinstance(indicador_obj, dict): 
            return None
        return indicador_obj.get("valor")

    @staticmethod
    def extraer_fecha_indicador_objeto(indicador_obj): # Ej: el objeto devuelto por las funciones anteriores
        """
        Extrae la fecha del valor de un indicador específico de un objeto ya parseado.
        """
        if not indicador_obj or not isinstance(indicador_obj, dict): 
            return None
        return indicador_obj.get("fecha")

    @staticmethod
    def guardar_en_bd(nombre_indicador, fecha_indicador, valor, usuario_id):
        """
        Guarda un registro de indicador en la base de datos.
        """
        dto = IndicadorEconomico(
            nombre_indicador=nombre_indicador.upper(), # 'UF', 'DOLAR'
            fecha_indicador=fecha_indicador, # '2025-11-04'
            valor=valor, # 39618.08
            usuario_consulta_id=usuario_id,
            proveedor="Findic.cl"
        )
        dao = IndicadorEconomicoDAO()
        return dao.guardar_registro(dto)
