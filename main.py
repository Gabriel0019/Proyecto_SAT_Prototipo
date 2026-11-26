import flet as ft
from services.auth import autenticar_usuario
from views.login_view import login_view
from views.home_view import home_view

def main(page: ft.Page):
    page.title = "SAT - Sistema de Nómina"
    page.bgcolor = "#F3F5F9"
    page.padding = 0

    def validar_login(nombre_usuario, contrasena):
        try:
            usuario = autenticar_usuario(nombre_usuario, contrasena)
        except Exception:
            return "error"
        if usuario is None:
            return "invalid"
        ir_a_vista("home", usuario)
        return "ok"

    vistas = {
        "login": lambda: page.add(login_view(page, validar_login)),
        "home": lambda usuario: page.add(home_view(page,
                                     usuario["nombre_usuario"], usuario["rol"], ir_a_vista)),
    }

    def ir_a_vista(nombre: str, *args):
        page.clean()
        vistas[nombre](*args)
        page.update()

    ir_a_vista("login")

if __name__ == "__main__":
    ft.app(target=main)
