import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

def obtener_conexion():
    parametros = {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": os.getenv("DB_PORT", "5432"),
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    }
    faltantes = [
        clave for clave in ("dbname", "user", "password")
        if not parametros[clave]
    ]
    if faltantes:
        raise RuntimeError("Configura en .env: " + ", ".join(faltantes))
    return psycopg.connect(**parametros)
