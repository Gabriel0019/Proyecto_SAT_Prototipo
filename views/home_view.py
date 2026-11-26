import flet as ft
from components.menu import crear_menu

COLOR_PRIMARIO = "#173B78"
COLOR_MUTED = "#667085"
SOMBRA_SUAVE = ft.BoxShadow(blur_radius=10, color="#0000001A")


def tarjeta(titulo: str, valor: str) -> ft.Container:
    return ft.Container(
        expand=True,
        padding=20,
        bgcolor=ft.Colors.WHITE,
        border_radius=10,
        content=ft.Column(
            controls=[
                ft.Text(titulo, size=14, color=COLOR_MUTED),
                ft.Text(valor, size=27, weight=ft.FontWeight.BOLD, color=COLOR_PRIMARIO),
            ],
            spacing=8,
            tight=True,
        ),
    )


def home_view(page: ft.Page, nombre_usuario: str = "Usuario", rol: str = "", ir_a=None, on_logout=None):
    menu = crear_menu(page, ir_a, activa="home") if ir_a else None

    def _logout(e):
        if on_logout:
            on_logout(e)
        elif ir_a:
            ir_a("login")
        else:
            page.go("/login")

    kpis = [
        ("Funcionarios registrados", "0"),
        ("Status vigentes", "0"),
        ("Incidencias totales", "0"),
    ]

    contenido = ft.Container(
        expand=True,
        padding=25,
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            "Panel de Control",
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=COLOR_PRIMARIO,
                            expand=True,
                        ),
                        ft.OutlinedButton(
                            text="Cerrar sesión",
                            icon=ft.Icons.LOGOUT,
                            on_click=_logout,
                        ),
                    ]
                ),
                ft.Text(f"Sesión: {nombre_usuario} | Rol: {rol}", size=15, color=COLOR_MUTED),
                ft.Row(
                    controls=[tarjeta(t, v) for t, v in kpis],
                    spacing=15,
                ),
                ft.Container(
                    expand=True,
                    padding=20,
                    bgcolor=ft.Colors.WHITE,
                    border_radius=10,
                    shadow=SOMBRA_SUAVE,
                    content=ft.Column(
                        controls=[
                            ft.Text("Actividad del sistema", size=18, weight=ft.FontWeight.BOLD),
                            ft.Text(
                                "Aquí se mostrarán los registros y novedades del sistema.",
                                color=COLOR_PRIMARIO,
                            ),
                        ],
                        spacing=12,
                    ),
                ),
            ],
            spacing=18,
            expand=True,
        ),
    )

    if not menu:
        return contenido

    return ft.Row(
        controls=[
            menu,
            ft.VerticalDivider(width=1),
            contenido,
        ],
        expand=True,
        spacing=0,
    )