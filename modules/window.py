"""
Модуль для настроек главного окна приложения
"""

from PyQt6.QtWidgets import QMainWindow
from modules.app import app 


main_window = QMainWindow()

primary_screen = app.primaryScreen()

primary_screen_size = primary_screen.size()

screen_width = primary_screen_size.width()
screen_height = primary_screen_size.height()

window_width = 100
window_height = 100

x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2

main_window.setGeometry(
    x,
    y,
    window_width, # ширина
    window_height # высота
)

main_window.setWindowTitle("Weather app")
