import flet as ft

OPCIONES = [
    ("home", "Inicio", ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
    ("empleados", "Empleados", ft.Icons.PEOPLE_OUTLINED, ft.Icons.PEOPLE),
    ("nomina", "Nómina", ft.Icons.RECEIPT_LONG_OUTLINED, ft.Icons.RECEIPT_LONG),
]


def crear_menu(page: ft.Page, ir_a, activa: str = "home") -> ft.NavigationRail:
    claves = [op[0] for op in OPCIONES]
    idx = claves.index(activa) if activa in claves else 0

    def _cambio(e: ft.ControlEvent):
        destino = claves[e.control.selected_index]
        if destino != activa:
            ir_a(destino)

    rail = ft.NavigationRail(
        selected_index=idx,
        extended=True,
        min_width=70,
        min_extended_width=200,
        label_type=ft.NavigationRailLabelType.ALL,
        leading=ft.IconButton(
            ft.Icons.MENU,
            on_click=lambda _: (setattr(rail, "extended", not rail.extended), page.update()),
        ),
        destinations=[
            ft.NavigationRailDestination(icon=ic, selected_icon=sic, label=lbl)
            for _, lbl, ic, sic in OPCIONES
        ],
        on_change=_cambio,
    )
    return rail
