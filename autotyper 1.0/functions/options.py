import os
from datasets.templates import templates

def clear(): # Очистка консоли
    os.system('cls' if os.name == 'nt' else 'clear')

def show_templates(): # Вывод шаблонов
    for i, items in enumerate(templates, start=1):
        print(i, items)