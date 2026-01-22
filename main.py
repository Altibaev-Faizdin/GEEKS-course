from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = "Notes"
    page.theme_mode = ft.ThemeMode.LIGHT

    notes_list = ft.Column()

    def view_notes(note_id, note_text, note_date, completed):
        note_field = ft.TextField(value=note_text, expand=True, read_only=True)
        date_text = ft.Text(note_date, size=12, color=ft.Colors.GREY)

        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: main_db.update_completed(
                note_id, int(e.control.value)
            )
        )

        def enable_edit(e):
            note_field.read_only = not note_field.read_only
            page.update()

        def save_note(e):
            main_db.update_note(note_id=note_id, new_note=note_field.value)
            note_field.read_only = True
            page.update()

        def delete_note(e):
            main_db.delete_note(note_id)
            notes_list.controls.remove(note_row)
            page.update()

        note_row = ft.Row(
            controls=[
                checkbox,
                ft.Column([note_field, date_text], expand=True),
                ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit),
                ft.IconButton(icon=ft.Icons.SAVE, on_click=save_note),
                ft.IconButton(
                    icon=ft.Icons.DELETE,
                    icon_color=ft.Colors.RED,
                    on_click=delete_note
                )
            ]
        )
        return note_row

    def load_notes():
        notes_list.controls.clear()
        for note in main_db.get_notes():
            notes_list.controls.append(view_notes(*note))
        page.update()

    def add_note_db(e):
        if note_input.value:
            note = note_input.value
            note_id, created_date = main_db.add_note(note)
            notes_list.controls.append(
                view_notes(note_id, note, created_date, 0)
            )
            note_input.value = ""
            page.update()

    def clear_completed(e):
        main_db.delete_completed_notes()
        load_notes()

    note_input = ft.TextField(label="New Note", expand=True, on_submit=add_note_db)
    add_button = ft.IconButton(icon=ft.Icons.ADD_CIRCLE, on_click=add_note_db)
    clear_button = ft.ElevatedButton(
        "Очистить выполненные",
        icon=ft.Icons.CLEANING_SERVICES,
        on_click=clear_completed
    )

    page.add(
        ft.Row([note_input, add_button]),
        clear_button,
        notes_list
    )

    load_notes()


if __name__ == '__main__':
    main_db.init_db()
    ft.app(target=main)
