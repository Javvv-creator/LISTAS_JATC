# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 4 ---")

lista = []

numero = int(input("Introduce un numero en la lista🔢: "))
while numero>=0:
    lista.append(numero)
    numero = int(input("Introduce un número en la lista🔢: "))

for numero in lista:
    print(numero," ",end="")