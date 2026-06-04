# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 9 ---")

temperaturas = []
for indice in range(1,6):
    temperatura = []
    temperatura.append(int(input("Dia %d. Temperatura máxima:" % indice)))
    temperatura.append(int(input("Dia %d. Temperatura minima:" % indice)))
    temperaturas.append(temperatura)

print("Temperaturas medias")

indice = 1
for temperatura in temperaturas:
    print("Dia %d. Temperatura media: %f:" % (indice,sum(temperatura)/len(temperatura)))
    indice += 1

temp_min = temperaturas [0][1];
for temperatura in temperaturas:
    if temperatura[1] < temp_min:
        temp_min = temperatura[1]

print("Dias con menos temperatura")
indice = 1
for temperatura in temperaturas:
    if temperatura[1] == temp_min:
        print("Dia %d" % indice)
        indice += 1

existe_temperatura = False
print("Dias con temperatura maxima✅: ")
temp_max = int(input("Introduce una temperatura: "))
indice = 1
for temperatura in temperaturas:
    if temperatura[0] == temp_max:
        print("Dia %d" % indice)
        existe_temperatura = True
    indice +=1
if not existe_temperatura:
    print("No hay ningun dia con dicha temperatura. ❌.")