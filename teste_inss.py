import pyautogui
import time
import random

c = 1

# criar função para escolher ou INSS ou Simples Nacional *

# Por enquanto, o programa não consegue pôr o valor correto + juros, ou seja
# é necessário conferir se há juros ou não, caso sim, tem que ser manual

pyautogui.PAUSE = 0.5

#Vai para o e-Cac

pyautogui.hotkey('alt', 'tab' )

pyautogui.click(700, 415, clicks=3)

pyautogui.hotkey('ctrl', 'c')

# #volta para o Questor

pyautogui.hotkey('ctrl', 'tab' )

pyautogui.click(1200, 295)

pyautogui.hotkey('ctrl', 'v')

pyautogui.PAUSE = 2

pyautogui.press('enter')

pyautogui.PAUSE = 1

pyautogui.write("1659")

pyautogui.PAUSE = 1

pyautogui.press('enter')

pyautogui.PAUSE = 1

pyautogui.write("8")

pyautogui.PAUSE = 1

pyautogui.press('enter')

pyautogui.PAUSE = 1

pyautogui.write("0")

pyautogui.PAUSE = 5

pyautogui.press('tab')

pyautogui.PAUSE = 5

pyautogui.write("Pagamento INSS")

pyautogui.press("tab")

# # Volta para o e-cac p/ pegar o valor da parcela

pyautogui.hotkey('ctrl', 'tab')

pyautogui.click(1180, 415, clicks=3)

pyautogui.hotkey('ctrl', 'c')

pyautogui.hotkey('ctrl', 'tab' )

pyautogui.hotkey('ctrl', 'v')

pyautogui.press('enter')

# Finalizou o lançamento

# Volta ao e-cac

pyautogui.hotkey('ctrl', 'tab' )

pyautogui.click(1325, 650, clicks=2) # unica vez que abaixa a tela 2 vezes

while c < 23:

    pyautogui.PAUSE = 0.5

    pyautogui.click(700, 370, clicks=3) # clica na data correta dps do 1º

    pyautogui.hotkey('ctrl', 'c')

    # #volta para o Questor

    pyautogui.hotkey('ctrl', 'tab')

    pyautogui.click(1200, 295)

    pyautogui.hotkey('ctrl', 'v')

    pyautogui.PAUSE = 2

    pyautogui.press('enter')

    pyautogui.PAUSE = 1

    pyautogui.write("1659")

    pyautogui.PAUSE = 1

    pyautogui.press('enter')

    pyautogui.PAUSE = 1

    pyautogui.write("8")

    pyautogui.PAUSE = 1

    pyautogui.press('enter')

    pyautogui.PAUSE = 1

    pyautogui.write("0")

    pyautogui.PAUSE = 5

    pyautogui.press('tab')

    pyautogui.PAUSE = 5

    pyautogui.write("Pagamento INSS")

    pyautogui.press("tab")

    # # Volta para o e-cac p/ pegar o valor da parcela

    pyautogui.hotkey('ctrl', 'tab')

    pyautogui.click(1180, 370, clicks=3) # clica no valor correto dps do 1º

    pyautogui.hotkey('ctrl', 'c')

    pyautogui.hotkey('ctrl', 'tab')

    pyautogui.hotkey('ctrl', 'v')

    pyautogui.press('enter')

    # Finalizou o lançamento

    # Volta ao e-cac

    pyautogui.hotkey('ctrl', 'tab')

    pyautogui.click(1325, 650) # depois da 1ª todas abaixam a tela assim

    c += 1

# roda tudo de novo


# pyautogui.click -> clicar em algum lugar da tela
# pyautogui.write -> escrever um texto
# pyautogui.press -> pressionar uma tecla do teclado