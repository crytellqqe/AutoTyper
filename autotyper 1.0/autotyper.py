from functions.main_func import (
    menu, template_choice, f10_templates,
    template_management
)
from functions.typer import typer, typer_scr

import keyboard

# Запуск скрипта
menu()

# Горячие клавиши
keyboard.add_hotkey('ctrl + f9', template_choice)
keyboard.add_hotkey('f10', f10_templates)
keyboard.add_hotkey('ctrl + f10', template_management)
keyboard.add_hotkey('f7', typer)
keyboard.add_hotkey('f8', typer_scr)
    
keyboard.wait('alt+del')