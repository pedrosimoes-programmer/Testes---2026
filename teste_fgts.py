import pyautogui
import time
import random

pyautogui.PAUSE = 0.5

pyautogui.hotkey('alt', 'tab' )


pyautogui.click(630, 320, clicks=3)

pyautogui.hotkey('ctrl', 'c')

#volta para o Questor

pyautogui.hotkey('ctrl', 'tab' )

pyautogui.click(1200, 295)

pyautogui.hotkey('ctrl', 'v')

pyautogui.press('enter')

pyautogui.write("1660")

pyautogui.press('enter')

pyautogui.write("8")

pyautogui.press('enter')

pyautogui.write("0")

pyautogui.press('enter')

pyautogui.PAUSE = 6

pyautogui.write("Pagamento FGTS")

pyautogui.press('enter')

pyautogui.hotkey('ctrl', 'tab' )

pyautogui.click(800, 320, clicks=3)

pyautogui.hotkey('ctrl', 'c')

pyautogui.hotkey('ctrl', 'tab')


# pyautogui.click -> clicar em algum lugar da tela
# pyautogui.write -> escrever um texto
# pyautogui.press -> pressionar uma tecla do teclado