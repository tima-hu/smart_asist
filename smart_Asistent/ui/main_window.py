# smart_assistant/ui/main_window.py
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QTabWidget, QLabel
)
from ui.notes_tab import NotesTab
from ui.weather_tab import WeatherTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Умный ассистент")
        self.setGeometry(300, 200, 800, 600)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Вкладки
        self.init_tabs()

    def init_tabs(self):
        self.notes_tab = NotesTab()
        self.weather_tab = WeatherTab()
        self.news_tab = QWidget()

        self.news_tab.setLayout(QVBoxLayout())
        self.news_tab.layout().addWidget(QLabel("Новости"))

        self.tabs.addTab(self.notes_tab, "📝 Заметки")
        self.tabs.addTab(self.weather_tab, "🌤 Погода")
        self.tabs.addTab(self.news_tab, "📰 Новости")