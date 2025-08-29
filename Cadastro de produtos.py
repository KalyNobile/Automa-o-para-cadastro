
import pyautogui
import time

import pyautogui
import pandas as pd 
import time 

pyautogui.hotkey("win", "r")
time.sleep(1)
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(5)

pyautogui.hotkey("ctrl", "l")

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(6)

pyautogui.click(x=883, y=371)
pyautogui.write("python@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.click(x=675, y=541)


tabela = pd.read_csv(r"C:\Users\Adm\Downloads\Aula 01\produtos.csv")  
import pandas as pd

print(tabela)


#  Cadastrar um produto
for linha in tabela.index:
    pyautogui.click(x=653, y=294)
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    pyautogui.scroll(5000)
    # Passo 5: Repetir o processo de cadastro até o fim