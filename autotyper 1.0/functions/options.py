import os

def clear(): # Очистка консоли
    os.system('cls' if os.name == 'nt' else 'clear')