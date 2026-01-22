from settings import path_db
from db import sql_queries
import sqlite3
from datetime import datetime


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.note_table)
    conn.commit()
    conn.close()


def add_note(note):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    created_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute(sql_queries.insert_note, (note, created_date))
    conn.commit()

    note_id = cursor.lastrowid
    conn.close()
    return note_id, created_date


def get_notes():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.select_note)
    notes = cursor.fetchall()
    conn.close()
    return notes


def update_note(note_id, new_note):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.update_note, (new_note, note_id))
    conn.commit()
    conn.close()


def update_completed(note_id, completed):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.update_completed, (completed, note_id))
    conn.commit()
    conn.close()


def delete_note(note_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.delete_note, (note_id,))
    conn.commit()
    conn.close()


def delete_completed_notes():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(sql_queries.delete_completed)
    conn.commit()
    conn.close()
