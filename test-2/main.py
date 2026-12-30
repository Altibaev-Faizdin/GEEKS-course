from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column()
    current_filter = 'all'

    def load_products():
        product_list.controls.clear()
        products = main_db.get_products(current_filter)

        bought = 0
        for product_id, name, count, completed in products:
            if completed == 1:
                bought += 1
            product_list.controls.append(
                view_product(product_id, name, count, completed)
            )

        counter.value = f'Куплено {bought} / {len(products)}'
        page.update()

    def view_product(product_id, name, count, completed):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_completed(product_id, e.control.value)
        )

        text = ft.Text(f'{name} - {count}')

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            on_click=lambda e: delete_product(product_id)
        )

        return ft.Row(controls=[checkbox, text, delete_button])

    def add_product_db(e):
        if product_name.value and product_count.value:
            main_db.add_product(
                name=product_name.value,
                count=int(product_count.value)
            )
            product_name.value = ""
            product_count.value = ""
            load_products()

    def toggle_completed(product_id, value):
        main_db.set_completed(product_id, int(value))
        load_products()

    def delete_product(product_id):
        main_db.delete_product(product_id)
        load_products()

    def set_filter(filter_type):
        nonlocal current_filter
        current_filter = filter_type
        load_products()

    product_name = ft.TextField(label="Товар", expand=True)
    product_count = ft.TextField(label="Кол-во", width=100)
    add_button = ft.IconButton(icon=ft.Icons.ADD, on_click=add_product_db)

    add_row = ft.Row(controls=[product_name, product_count, add_button])

    filter_row = ft.Row(controls=[
        ft.ElevatedButton('Все', on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Купленные", on_click=lambda e: set_filter("completed")),
        ft.ElevatedButton("Не купленные", on_click=lambda e: set_filter("uncompleted")),
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    counter = ft.Text("Куплено: 0 / 0")

    page.add(
        add_row,
        filter_row,
        counter,
        product_list
    )

    load_products()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
