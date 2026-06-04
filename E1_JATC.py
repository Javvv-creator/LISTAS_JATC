# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 1 ---")

import random
listas_numeros =   []
for indice in range(1,11):
    listas_numeros.append(random.randint(1,10))

for numero in listas_numeros:
    print(numero, " ", numero ** 2, " ", numero ** 3)