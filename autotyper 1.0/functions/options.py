import os

def clear(): # Очистка консоли
    os.system('cls' if os.name == 'nt' else 'clear')

def show_templates(): # Вывод шаблонов
    from functions.menus import templates
    for i, items in enumerate(templates, start=1):
        print(i, items)