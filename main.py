from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = "Todo List"
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()

    def view_tasks(task_id, task_text):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        def enable_edit(e):
            task_field.read_only = not task_field.read_only
            page.update()

        def save_task(e):
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            task_field.read_only = True
            page.update()

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)
        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_task)

        return ft.Row(controls=[task_field, edit_button, save_button])

    def add_task_db(e):
        if task_input.value:
            task = task_input.value
            task_id = main_db.add_task(task=task)
            print(f"Adding task: {task} with ID: {task_id}")
            task_list.controls.append(view_tasks(task_id=task_id, task_text=task))
            task_input.value = ""
            page.update()

    # ---- UI ----
    task_input = ft.TextField(label="New Task", expand=True, on_submit=add_task_db)
    task_button = ft.IconButton(icon=ft.Icons.ADD_CIRCLE, on_click=add_task_db)
    send_task = ft.Row(controls=[task_input, task_button])

    page.add(send_task, task_list)


if __name__ == '__main__':
    main_db.init_db()
    ft.app(target=main)

    