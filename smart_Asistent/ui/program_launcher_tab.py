import subprocess
import sys
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
)

class ProgramLauncherTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.program_input = QLineEdit()
        self.program_input.setPlaceholderText("Введите команду или путь к программе")

        self.launch_button = QPushButton("Запустить")
        self.launch_button.clicked.connect(self.launch_program)

        self.status_label = QLabel("")

        hlayout = QHBoxLayout()
        hlayout.addWidget(self.program_input)
        hlayout.addWidget(self.launch_button)

        layout.addLayout(hlayout)
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def launch_program(self):
        cmd = self.program_input.text().strip()
        if not cmd:
            QMessageBox.warning(self, "Ошибка", "Введите команду или путь")
            return

        try:
            if sys.platform == "win32":
                subprocess.Popen(cmd, shell=True)
            else:
                subprocess.Popen(cmd.split())
            self.status_label.setText(f"Запущено: {cmd}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось запустить программу:\n{e}")
