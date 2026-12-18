from modules import app, main_window

# Все show() и настройки интерфейса (всех виджетов) 
# должны быть выполнены до exec()

def main():
    
    try:
        main_window.show() # show() - показывает виджет
        app.exec() # exec - execute - с англ. «выполнить». exec() запускает приложение
    except Exception as error:
        print("error")

if __name__ == "__main__":
    main()