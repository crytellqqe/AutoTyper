from functions.main_func import templates, template_index
import time
import keyboard

def typer(): # Функция для печати один раз
    time.sleep(0.05)

    keyboard.write(templates[template_index], delay=0.025)
    keyboard.press_and_release('enter')

def typer_scr(): # Функция для печати без остановки (по кругу)
    while True:
        time.sleep(0.05)

        keyboard.write(templates[template_index], delay=0.025)
        keyboard.press_and_release('enter')

        if keyboard.is_pressed('del'):
            break