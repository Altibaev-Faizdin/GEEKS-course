note_table = """CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        note TEXT NOT NULL,
        date TEXT
)
"""

insert_note = 'INSERT INTO notes (note, date) VALUES (?, ?)'


select_note = 'SELECT id, note, date FROM notes'


update_note = 'UPDATE notes SET note = ? WHERE id = ?'


delete_note = 'DELETE FROM notes WHERE id = ?'
