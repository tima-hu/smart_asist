# smart_assistant/ui/notes_tab.py
import sqlite3
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QListWidget, QLineEdit, QMessageBox
)

DB_NAME = "assistant.db"

class NotesTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_db()
        self.init_ui()
        self.load_notes()

    def init_ui(self):
        layout = QVBoxLayout()

        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("Введите заметку...")

        add_button = QPushButton("Добавить")
        add_button.clicked.connect(self.add_note)

        top_layout = QHBoxLayout()
        top_layout.addWidget(self.note_input)
        top_layout.addWidget(add_button)

        self.note_list = QListWidget()
        self.note_list.itemDoubleClicked.connect(self.delete_note)

        layout.addLayout(top_layout)
        layout.addWidget(self.note_list)

        self.setLayout(layout)

    def init_db(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                content TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    def load_notes(self):
        self.note_list.clear()
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT id, content FROM notes ORDER BY id DESC")
        for note_id, content in cursor.fetchall():
            self.note_list.addItem(f"{note_id}: {content}")
        conn.close()

    def add_note(self):
        content = self.note_input.text().strip()
        if not content:
            QMessageBox.warning(self, "Ошибка", "Заметка не может быть пустой")
            return

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO notes (content) VALUES (?)", (content,))
        conn.commit()
        conn.close()

        self.note_input.clear()
        self.load_notes()

    def delete_note(self, item):
        note_id = item.text().split(":")[0]
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        conn.commit()
        conn.close()

        self.load_notes()
