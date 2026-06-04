# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 2 ---")

lista1 = []
lista2 = []

for indice in range(1, 6):
    lista1.append(input("Ingrese la cadena 🔢 %d:" % indice))

lista2 = lista1[ : :- 1]

for cadena in lista2:
    print(cadena)