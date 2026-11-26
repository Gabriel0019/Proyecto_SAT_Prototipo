FRONTEND FLET + POSTGRESQL (SIN FLASK)

Este proyecto supone que ya existe:
- roles_de_usuario(id, nombre)
- usuarios(id, nombre_usuario, password_hash, rol_id, estado, creado_el)

La tabla usuarios debe tener:
id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
nombre_usuario VARCHAR(60) NOT NULL UNIQUE,
password_hash TEXT NOT NULL,
rol_id UUID REFERENCES roles_de_usuario(id),
estado BOOLEAN NOT NULL DEFAULT TRUE,
creado_el TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP

INSTALACIÓN:
1. py -m pip install -r requirements.txt
2. Copia .env.example como .env y completa los datos de PostgreSQL.
3. Ejecuta py crear_usuario.py para crear un usuario vinculado a un rol existente.
4. Ejecuta py main.py para abrir el Login.

La contraseña se almacena como hash PBKDF2-SHA256, no como texto plano.
No compartas el archivo .env ni lo subas a Git.
Si tu tabla usuarios tiene nombres de columnas distintos, habrá que adaptar
las consultas de services/auth.py y crear_usuario.py.
