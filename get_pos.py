import pyautogui as pg
from pynput import keyboard
from time import sleep


def get_pos():
    x = pg.position().x
    y = pg.position().y
    print(x, y)


atalho = keyboard.GlobalHotKeys({"=": get_pos})
atalho.start()
while True:
    sleep(60)
