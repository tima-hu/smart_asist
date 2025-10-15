from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QMessageBox
from PyQt6.QtCore import QThread, pyqtSignal
import core.voice_commands as vc

class ListenThread(QThread):
    recognized = pyqtSignal(str)

    def run(self):
        text = vc.listen()
        if text:
            self.recognized.emit(text)
        else:
            self.recognized.emit("")

class VoiceTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.listen_button = QPushButton("Говорить")
        self.listen_button.clicked.connect(self.start_listening)

        self.result_label = QLabel("Распознанный текст появится здесь")

        layout.addWidget(self.listen_button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def start_listening(self):
        self.thread = ListenThread()
        self.thread.recognized.connect(self.on_recognized)
        self.thread.start()

    def on_recognized(self, text):
        if text:
            self.result_label.setText(f"Вы сказали: {text}")
        else:
            QMessageBox.warning(self, "Ошибка", "Не удалось распознать речь")
