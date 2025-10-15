# smart_assistant/ui/news_tab.py
import requests
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QListWidget, QMessageBox
)

API_KEY = "your_newsapi_key"  # Зарегистрируйся на newsapi.org и вставь сюда ключ

class NewsTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.news_list = QListWidget()
        self.refresh_button = QPushButton("Обновить новости")
        self.refresh_button.clicked.connect(self.load_news)

        layout.addWidget(self.refresh_button)
        layout.addWidget(self.news_list)

        self.setLayout(layout)

        self.load_news()

    def load_news(self):
        url = f"https://newsapi.org/v2/top-headlines?country=ru&apiKey={API_KEY}"

        try:
            response = requests.get(url)
            data = response.json()
            if data.get("status") != "ok":
                raise Exception(data.get("message", "Ошибка получения новостей"))

            self.news_list.clear()
            for article in data.get("articles", [])[:10]:  # первые 10 новостей
                title = article.get("title", "Без заголовка")
                self.news_list.addItem(title)

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))
