import flet as ft

COLOR_AZUL = "#173B78"
COLOR_BOTON = "#1E4B91"
COLOR_TEXTO = "#010C24"
COLOR_ERROR = "#B42318"
SOMBRA_CARD = ft.BoxShadow(blur_radius=12, color="#00000018")

MENSAJES_ERROR = {
    "invalid": "Usuario o contraseña incorrectos.",
    "error": "No se pudo conectar con PostgreSQL. Revisa .env y la estructura de las tablas.",
}


def login_view(page: ft.Page, on_login):

    usuario = ft.TextField(
        label="Usuario",
        prefix_icon=ft.Icons.PERSON_OUTLINE,
        autofocus=True,
        width=320,
        border_radius=8,
        color=COLOR_TEXTO,
    )
    contrasena = ft.TextField(
        label="Contraseña",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True,
        can_reveal_password=True,
        width=320,
        border_radius=8,
        color=COLOR_TEXTO,
    )
    mensaje = ft.Text(
        "",
        size=12,
        color=COLOR_ERROR,
        width=320,
        text_align=ft.TextAlign.CENTER,
    )

    def ingresar(e=None):
        user_val = (usuario.value or "").strip()
        pass_val = contrasena.value or ""

        if not user_val or not pass_val:
            mensaje.value = "Introduce el usuario y la contraseña."
            page.update()
            return

        resultado = on_login(user_val, pass_val)
        if resultado in MENSAJES_ERROR:
            mensaje.value = MENSAJES_ERROR[resultado]
            page.update()

    contrasena.on_submit = ingresar

    return ft.Container(
        expand=True,
        alignment=ft.alignment.center,
        padding=20,
        content=ft.Container(
            width=420,
            padding=32,
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            shadow=SOMBRA_CARD,
            content=ft.Column(
                controls=[
                    ft.Text(
                        "SAT Anzoátegui",
                        size=26,
                        weight=ft.FontWeight.BOLD,
                        color=COLOR_AZUL,
                    ),
                    ft.Text(
                        "Módulo de status laboral",
                        size=15,
                        weight=ft.FontWeight.W_600,
                        color=COLOR_TEXTO,
                    ),
                    ft.Divider(height=12, color=ft.Colors.TRANSPARENT),
                    ft.Text(
                        "Iniciar sesión",
                        size=20,
                        weight=ft.FontWeight.BOLD,
                        color=COLOR_AZUL,
                    ),
                    usuario,
                    contrasena,
                    mensaje,
                    ft.ElevatedButton(
                        text="Ingresar",
                        width=320,
                        height=42,
                        on_click=ingresar,
                        style=ft.ButtonStyle(
                            bgcolor=COLOR_BOTON,
                            color=ft.Colors.WHITE,
                            shape=ft.RoundedRectangleBorder(radius=8),
                        ),
                    ),
                    ft.Text(
                        "Gestión integral de vacaciones, reposos y suspensiones",
                        size=12,
                        color=COLOR_TEXTO,
                        text_align=ft.TextAlign.CENTER,
                        width=320,
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
                tight=True,
            ),
        ),
    )
