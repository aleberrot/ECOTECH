
from cryptography.fernet import Fernet
import os
from dotenv import load_dotenv

load_dotenv()

class CifradoService:
    @staticmethod
    def _inicializar_fernet():
        clave_base64 = os.getenv("CLAVE_CIFRADO")
        if not clave_base64:
            raise ValueError("La variable de entorno CLAVE_CIFRADO no está configurada.")
        return Fernet(clave_base64.encode())

    _fernet = _inicializar_fernet()

    @staticmethod
    def cifrar_dato(texto_plano: str) -> str:
        """
        Cifra un string y lo devuelve como string codificado en base64.
        """
        if not texto_plano:
            return texto_plano
        texto_bytes = texto_plano.encode('utf-8')
        texto_cifrado_bytes = CifradoService._fernet.encrypt(texto_bytes)
        return texto_cifrado_bytes.decode('utf-8') # Devuelve string

    @staticmethod
    def descifrar_dato(texto_cifrado: str) -> str:
        """
        Descifra un string previamente cifrado y lo devuelve como string plano.
        """
        if not texto_cifrado:
            return texto_cifrado
        try:
            texto_cifrado_bytes = texto_cifrado.encode('utf-8')
            texto_plano_bytes = CifradoService._fernet.decrypt(texto_cifrado_bytes)
            return texto_plano_bytes.decode('utf-8')
        except Exception as e:
            print(f"❌ Error al descifrar dato: {e}")
            return None # o lanza una excepción específica