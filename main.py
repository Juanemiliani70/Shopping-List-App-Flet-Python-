import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Compras"
    page.bgcolor = ft.Colors.BLUE_GREY_800
    page.padding = 20

    titulo = ft.Text(
        "Lista de Compras con Flet",
        size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.WHITE,
        text_align=ft.TextAlign.CENTER,
    )

    shopping_list = ft.Column(scroll=ft.ScrollMode.AUTO)

    item_input = ft.TextField(
        hint_text="Añadir artículo...",
        border_color=ft.Colors.AMBER,
        color=ft.Colors.WHITE,
        width=300,
        text_align=ft.TextAlign.CENTER,
    )

    quantity_input = ft.TextField(
        hint_text="Cantidad",
        border_color=ft.Colors.AMBER,
        color=ft.Colors.WHITE,
        width=100,
        text_align=ft.TextAlign.CENTER,
    )

    categories = ["Sin categoría", "Alimentos", "Limpieza", "Electrónica", "Ropa"]

    def add_item(e):
        if item_input.value:
            quantity = quantity_input.value if quantity_input.value else "1"

            category_text = ft.Text(
                f"Categoría: {categories[0]}",
                color=ft.Colors.AMBER_200,
            )

            def update_category(ev):
                category_text.value = f"Categoría: {ev.control.value}"
                page.update()

            category_dropdown = ft.Dropdown(
                options=[ft.dropdown.Option(category) for category in categories],
                value=categories[0],
                on_change=update_category,
                color=ft.Colors.AMBER,
                width=150,
            )

            # Creamos el ListTile sin el botón aún
            new_item = ft.ListTile(
                leading=ft.Checkbox(value=False, fill_color=ft.Colors.AMBER),
                title=ft.Text(f"{item_input.value} (x{quantity})", color=ft.Colors.WHITE),
                subtitle=ft.Row(
                    [category_text, category_dropdown],
                    alignment=ft.MainAxisAlignment.START,
                    spacing=10,
                ),
                trailing=None,
            )

            # Asignamos el botón de borrar usando new_item ya definido
            new_item.trailing = ft.IconButton(
                icon=ft.Icons.DELETE,
                icon_color=ft.Colors.RED_400,
                on_click=lambda e: (shopping_list.controls.remove(new_item), page.update()),
            )

            shopping_list.controls.append(new_item)
            item_input.value = ""
            quantity_input.value = ""
            page.update()

    add_button = ft.OutlinedButton(
        text="Añadir a la lista",
        on_click=add_item,
        style=ft.ButtonStyle(
            color=ft.Colors.AMBER,
            side=ft.BorderSide(2, ft.Colors.AMBER),
        ),
    )

    fila_input = ft.Row(
        [item_input, quantity_input, add_button],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=10,
    )

    def clear_list(e):
        shopping_list.controls.clear()
        page.update()

    clear_button = ft.IconButton(
        icon=ft.Icons.CLEANING_SERVICES,
        tooltip="Limpiar lista",
        on_click=clear_list,
        icon_color=ft.Colors.AMBER,
    )

    def show_stats(e):
        total_items = len(shopping_list.controls)
        checked_items = sum(
            1 for item in shopping_list.controls if item.leading.value
        )
        category_counts = {}
        for item in shopping_list.controls:
            category = item.subtitle.controls[1].value
            category_counts[category] = category_counts.get(category, 0) + 1

        stats_text = (
            f"Total: {total_items}, "
            f"Comprados: {checked_items}, "
            f"Pendientes: {total_items - checked_items}\n"
        )
        stats_text += "Categorías:\n" + "\n".join(
            [f"{cat}: {count}" for cat, count in category_counts.items()]
        )

        snack = ft.SnackBar(
            content=ft.Text(stats_text, color=ft.Colors.BLACK),
            bgcolor=ft.Colors.AMBER,
        )

        page.overlay.append(snack)
        snack.open = True
        page.update()

    stats_button = ft.TextButton(
        text="Estadísticas",
        on_click=show_stats,
        style=ft.ButtonStyle(
            color=ft.Colors.AMBER,
        ),
    )

    fila_botones = ft.Row(
        [clear_button, stats_button],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=10,
    )

    page.add(
        titulo,
        fila_input,
        fila_botones,
        ft.Divider(height=20, thickness=2, color=ft.Colors.AMBER),
        shopping_list,
    )

ft.app(target=main)
