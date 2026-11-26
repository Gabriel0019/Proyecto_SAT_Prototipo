import hashlib
import hmac
import secrets

ITERACIONES = 600_000

def generar_hash(contrasena):
    sal = secrets.token_bytes(16)
    resultado = hashlib.pbkdf2_hmac(
        "sha256", contrasena.encode("utf-8"), sal, ITERACIONES
    )
    return f"pbkdf2_sha256${ITERACIONES}${sal.hex()}${resultado.hex()}"

def verificar_contrasena(contrasena, hash_guardado):
    try:
        algoritmo, iteraciones, sal_hex, hash_hex = hash_guardado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        resultado = hashlib.pbkdf2_hmac(
            "sha256", contrasena.encode("utf-8"),
            bytes.fromhex(sal_hex), int(iteraciones)
        )
        return hmac.compare_digest(resultado.hex(), hash_hex)
    except (ValueError, TypeError, AttributeError):
        return False
