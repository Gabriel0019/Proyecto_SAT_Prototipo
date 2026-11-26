
from database.connection import obtener_conexion

def autenticar_usuario(nombre_usuario, contrasena):
    consulta = """
        SELECT u.nombre_usuario, u.password_hash, r.nombre AS rol
        FROM usuarios AS u
        LEFT JOIN roles_de_usuario AS r ON r.id = u.rol_id
        WHERE u.nombre_usuario = %s AND u.estado = TRUE
        LIMIT 1;
    """

    with obtener_conexion() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(consulta, (nombre_usuario,))
            fila = cursor.fetchone()

    if fila is None:
        return None

    nombre, contrasena_db, rol = fila

    if contrasena != contrasena_db:
        return None

    return {
        "nombre_usuario": nombre,
        "rol": rol or "Sin rol"
    }