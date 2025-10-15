# smart_assistant/ui/weather_tab.py
import requests
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit, QMessageBox

API_KEY = "5459ea068ba79b14cf5735b355cf633f"  # Твой ключ OpenWeatherMap

class WeatherTab(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("Введите город...")

        self.result_label = QLabel("Погода не загружена")

        self.search_button = QPushButton("Узнать погоду")
        self.search_button.clicked.connect(self.get_weather)

        layout.addWidget(self.city_input)
        layout.addWidget(self.search_button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def get_weather(self):
        city = self.city_input.text().strip()
        if not city:
            QMessageBox.warning(self, "Ошибка", "Введите название города")
            return

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"

        try:
            response = requests.get(url)
            data = response.json()
            if data.get("cod") != 200:
                raise Exception(data.get("message", "Ошибка получения данных"))

            weather = data["weather"][0]["description"]
            temp = data["main"]["temp"]
            self.result_label.setText(f"{city.title()}: {weather}, {temp}°C")

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", str(e))
