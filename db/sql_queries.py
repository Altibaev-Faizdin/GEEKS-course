note_table = """CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        note TEXT NOT NULL,
        date TEXT,
        completed INTEGER DEFAULT 0
)
"""

insert_note = 'INSERT INTO notes (note, date, completed) VALUES (?, ?, 0)'

select_note = 'SELECT id, note, date, completed FROM notes'

update_note = 'UPDATE notes SET note = ? WHERE id = ?'

delete_note = 'DELETE FROM notes WHERE id = ?'

delete_completed = 'DELETE FROM notes WHERE completed = 1'

update_completed = 'UPDATE notes SET completed = ? WHERE id = ?'