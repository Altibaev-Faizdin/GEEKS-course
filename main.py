from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = "Notes"
    page.theme_mode = ft.ThemeMode.LIGHT

    notes_list = ft.Column()

    def view_notes(note_id, note_text, note_date):
        note_field = ft.TextField(value=note_text, expand=True, read_only=True)
        date_text = ft.Text(note_date, size=12, color=ft.Colors.GREY)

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

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)
        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_note)
        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color=ft.Colors.RED,
            on_click=delete_note
        )

        note_row = ft.Row(
            controls=[
                ft.Column([note_field, date_text], expand=True),
                edit_button,
                save_button,
                delete_button
            ]
        )
        return note_row

    def add_note_db(e):
        if note_input.value:
            note = note_input.value
            note_id, created_date = main_db.add_note(note)
            notes_list.controls.append(
                view_notes(note_id, note, created_date)
            )
            note_input.value = ""
            page.update()

    note_input = ft.TextField(label="New Note", expand=True, on_submit=add_note_db)
    add_button = ft.IconButton(icon=ft.Icons.ADD_CIRCLE, on_click=add_note_db)

    page.add(ft.Row([note_input, add_button]), notes_list)


if __name__ == '__main__':
    main_db.init_db()
    ft.app(target=main)