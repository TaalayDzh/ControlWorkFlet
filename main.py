import flet as ft

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    purchase_column = ft.Column()

    purchase_input = ft.TextField(
        label="Введите товар:",
        expand=True
    )

    def create_purchase(name):
        checkbox = ft.Checkbox(label=name)

        def delete_purchase(e):
            purchase_column.controls.remove(row)
            page.update()

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            tooltip="Удалить товар!",
            on_click=delete_purchase
        )

        row = ft.Row(
            [checkbox, delete_button],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )
        return row

    def add_item(e):
        if purchase_input.value.strip() == "":
            return

        new_item = create_purchase(purchase_input.value)
        purchase_column.controls.append(new_item)

        purchase_input.value = ""
        page.update()

    add_button = ft.ElevatedButton(
        text="Добавить товар в корзину!",
        icon=ft.Icons.ADD,
        on_click=add_item
    )

    page.add(
        ft.Row([purchase_input, add_button]),
        purchase_column
    )

ft.app(target=main)

