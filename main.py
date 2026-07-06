import time
import pygame
import pyautogui as pg
from pynput.mouse import Button, Controller
from pynput import keyboard

vezes_erradas_na_partida = 0
vezes_ganhadas = 0

pygame.mixer.init()
wrong = pygame.mixer.Sound("wrong.mp3")
parabens = pygame.mixer.Sound("parabens.mp3")

m = Controller()


def comprar_cartas():
    m.position = (368, 211)
    m.click(Button.left)
    m.position = (591, 246)


def jogo_perdeu():
    global vezes_erradas_na_partida

    wrong.play()
    m.position = (300, 79)
    m.click(Button.left)

    vezes_erradas_na_partida += 1
    print(f"Vezes erradas na partida: {vezes_erradas_na_partida}")


def ganhou():
    global vezes_erradas_na_partida, vezes_ganhadas

    parabens.play()
    m.position = (170, 73)
    m.click(Button.left, 2)

    vezes_erradas_na_partida = 0
    vezes_ganhadas += 1

    print(f"Vezes ganhadas: {vezes_ganhadas}")
    time.sleep(2)


def encontrou(imagem):
    try:
        return pg.locateOnScreen(imagem, confidence=0.8, grayscale=True)
    except pg.ImageNotFoundException:
        return None


falhas = [
    "falha.png",
    "falha2.png",
    "falha3.png",
]

atalho = keyboard.GlobalHotKeys({"c": comprar_cartas})
atalho.start()

print("Iniciou!")
while True:
    # Procura as telas de falha
    for imagem in falhas:
        if encontrou(imagem):
            jogo_perdeu()
            break

    # Procura a tela de vitória
    if encontrou("parabens.png"):
        ganhou()


    time.sleep(0.05)
