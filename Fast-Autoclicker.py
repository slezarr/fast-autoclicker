import threading
import time
from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

# ===== НАСТРОЙКИ =====
TOGGLE_KEY = KeyCode(char='f')   # старт/стоп
EXIT_KEY = KeyCode(char='q')     # выход

CPS = 5000  # желаемые клики в секунду
# =====================

mouse = Controller()

clicking = False
running = True


def click_loop():
    global clicking

    delay = 1 / CPS if CPS > 0 else 0

    while running:
        if clicking:
            mouse.click(Button.left)

            # минимальная задержка
            if delay > 0:
                time.sleep(delay)
        else:
            time.sleep(0.01)


def on_press(key):
    global clicking
    global running

    if key == TOGGLE_KEY:
        clicking = not clicking

        if clicking:
            print("Автокликер: ON")
        else:
            print("Автокликер: OFF")

    elif key == EXIT_KEY:
        running = False
        print("Выход...")
        return False


click_thread = threading.Thread(target=click_loop)
click_thread.start()

print("F = старт/стоп")
print("Q = выход")

with Listener(on_press=on_press) as listener:
    listener.join()
