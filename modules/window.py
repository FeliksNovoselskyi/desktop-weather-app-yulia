"""
Модуль для настроек главного окна приложения
"""

from PyQt6.QtWidgets import QMainWindow , QFrame
from modules.app import app 


# Главное окно и его настройки
main_window = QMainWindow()

primary_screen = app.primaryScreen()

primary_screen_size = primary_screen.size()

screen_width = primary_screen_size.width()
screen_height = primary_screen_size.height()

window_width = 1024
window_height = 800

x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2

main_window.setGeometry(
    x,
    y,
    window_width, # ширина
    window_height # высота
)

main_window.setWindowTitle("Weather app")

# Контент главного окна
frame_1 = QFrame(parent=main_window)
frame_1.setFixedSize(1000, 100)
frame_1.setStyleSheet("""
    background-color: red; 
    color: blue; 
    font-size: 10px;
""")

# setFixedSize(width, height) - указывает фиксированный размер для виджета
# setStyleSheet(str) - указывает стили для виджета
# """
#     стиль: значение; 
#     стиль: значение; 
#     стиль: значение;
# """


# Стили:
# background-color - фоновый цвет
# color - цвет текста
# font-size - размер шрифта

# 10px - 10 pixels