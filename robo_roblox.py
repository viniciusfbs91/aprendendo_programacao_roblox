"""
robo_roblox.py
--------------
Funções para controlar o mouse e o teclado automaticamente!
Com elas você consegue fazer o robô jogar no seu lugar. :)

IMPORTANTE: Antes de rodar qualquer script, troque para a janela do Roblox!
            Você tem alguns segundos depois de rodar o código para fazer isso.
"""

import pyautogui
import time

# Faz o pyautogui parar tudo se você mover o mouse para o canto da tela
pyautogui.FAILSAFE = True

# Tempo de pausa entre cada ação do pyautogui (deixa mais seguro)
pyautogui.PAUSE = 0.05


# ---------------------------------------------------------------------------
# FUNÇÕES PRINCIPAIS
# ---------------------------------------------------------------------------

def esperar(segundos):
    """
    Faz o robô esperar um tempo antes de fazer a próxima ação.

    Argumentos:
        segundos -- quantos segundos esperar (pode ser número com vírgula, ex: 0.5)

    Exemplo de uso:
        esperar(3)       # espera 3 segundos
        esperar(0.5)     # espera meio segundo
    """
    time.sleep(segundos)


def clicar(x, y, botao='esquerdo', segurar=False, tempo_segurar=1):
    """
    Move o mouse até a posição (x, y) na tela e clica.

    Argumentos:
        x            -- posição horizontal do mouse na tela (número em pixels)
        y            -- posição vertical do mouse na tela (número em pixels)
        botao        -- qual botão do mouse usar: 'esquerdo' ou 'direito'
                        padrão: 'esquerdo'
        segurar      -- True para segurar o botão pressionado, False para clique rápido
                        padrão: False
        tempo_segurar -- quantos segundos segurar o botão (só funciona quando segurar=True)
                        padrão: 1 segundo

    Exemplos de uso:
        clicar(500, 300)
            # clica com o botão esquerdo na posição x=500, y=300

        clicar(500, 300, botao='direito')
            # clica com o botão DIREITO na posição x=500, y=300

        clicar(500, 300, segurar=True, tempo_segurar=2)
            # segura o botão esquerdo por 2 segundos na posição x=500, y=300
            # útil para selecionar coisas ou arrastar
    """
    botao_traduzido = 'left' if botao == 'esquerdo' else 'right'

    pyautogui.moveTo(x, y)

    if segurar:
        pyautogui.mouseDown(button=botao_traduzido)
        time.sleep(tempo_segurar)
        pyautogui.mouseUp(button=botao_traduzido)
    else:
        pyautogui.click(button=botao_traduzido)


def pressionar_tecla(tecla, tempo=0.1):
    """
    Pressiona e segura uma tecla do teclado por um tempo e depois solta.

    Argumentos:
        tecla -- qual tecla pressionar (exemplos: 'w', 'a', 's', 'd', 'space', 'e')
        tempo -- quantos segundos segurar a tecla pressionada
                 padrão: 0.1 (décimo de segundo — um toque rápido)

    Exemplos de uso:
        pressionar_tecla('w')
            # aperta W por 0.1 segundo (toque rápido para andar um passo)

        pressionar_tecla('w', tempo=3)
            # segura W por 3 segundos (anda para frente por 3 segundos)

        pressionar_tecla('space', tempo=0.2)
            # aperta espaço por 0.2 segundo (pula!)

        pressionar_tecla('e', tempo=0.1)
            # aperta E rapidinho (pegar item, interagir)

    Nomes especiais de teclas no Roblox:
        'space'  -> espaço (pular)
        'shift'  -> shift (correr)
        'ctrl'   -> control
        'enter'  -> enter
    """
    pyautogui.keyDown(tecla)
    time.sleep(tempo)
    pyautogui.keyUp(tecla)
