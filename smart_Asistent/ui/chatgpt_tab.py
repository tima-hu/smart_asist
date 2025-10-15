# smart_assistant/ui/chatgpt_tab.py
import openai
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QTextEdit, QMessageBox
)

# Вставь сюда свой OpenAI API ключ
OPENAI_API_KEY = "your_openai_api_key"

openai.api_key = OPENAI_API_KEY

class ChatGPTTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.prompt_input = QLineEdit()
        self.prompt_input.setPlaceholderText("Введите вопрос...")

        self.ask_button = QPushButton("Спросить ChatGPT")
        self.ask_button.clicked.connect(self.ask_chatgpt)

        self.response_area = QTextEdit()
        self.response_area.setReadOnly(True)

        layout.addWidget(self.prompt_input)
        layout.addWidget(self.ask_button)
        layout.addWidget(self.response_area)

        self.setLayout(layout)

    def ask_chatgpt(self):
        prompt = self.prompt_input.text().strip()
        if not prompt:
            QMessageBox.warning(self, "Ошибка", "Введите вопрос")
            return

        self.response_area.setText("Обработка запроса...")

        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7,
            )
            answer = response.choices[0].message.content.strip()
            self.response_area.setText(answer)
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))
