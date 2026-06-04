# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 3 ---")

notas = []
for indice in range(1,6):
    while True:
        nota = int(input("Introduce la nota %d: " % indice))
        if nota>=0 and nota <= 100: break
    notas.append(nota)

print("Notas: ",end="")
for nota in notas:
    print(nota," ",end="")
print()
print("Nota media🟡: ",sum(notas)/len(notas))
print("Nota max🟢: ",max(notas))
print("Nota min🔴: ",min(notas))