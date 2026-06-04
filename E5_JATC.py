# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 5 ---")

import random
lista = []
for indice in range(1,11):
    lista.append(random.randint(1,10))

lista.sort()

for numero in lista:
    print(numero," ",end="")