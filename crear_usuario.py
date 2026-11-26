from getpass import getpass
from database.connection import obtener_conexion
from services.security import generar_hash

def main():
    nombre_usuario = input("Nombre de usuario: ").strip()
    nombre_rol = input("Nombre del rol existente: ").strip()
    contrasena = getpass("Contraseña: ")
    confirmacion = getpass("Confirma la contraseña: ")

    if not nombre_usuario or not nombre_rol or not contrasena:
        print("Todos los campos son obligatorios.")
        return
    if contrasena != confirmacion:
        print("Las contraseñas no coinciden.")
        return

    hash_contrasena = generar_hash(contrasena)
    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM roles_de_usuario WHERE nombre = %s;",
                (nombre_rol,)
            )
            rol = cursor.fetchone()
            if rol is None:
                print("No existe un rol con ese nombre.")
                return
            cursor.execute(
                """INSERT INTO usuarios
                   (nombre_usuario, password_hash, rol_id, estado)
                   VALUES (%s, %s, %s, TRUE);""",
                (nombre_usuario, hash_contrasena, rol[0])
            )
    print("Usuario creado correctamente.")

if __name__ == "__main__":
    main()
