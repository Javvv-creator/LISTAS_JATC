# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 8 ---")

nombres = [ ]
edades = [ ]

while True:
    nombre = input("Ingrese el nombre de un alumno👤:")
    if nombre != "*":
        nombres.append(nombre)
        edades.append(int(input("Ingrese su edad🔢:")))
    if nombre == "*": break;

edad_max = max(edades)

print("Alumnos mayores de edad✅: ")
for nombre, edad in zip(nombres, edades):
       if edad >= 18:
        print(nombre)

print("Alumnos mayores✅: ")
for nombre, edad in zip(nombres, edades):
    if edad == edad_max:
        print (nombre)

    