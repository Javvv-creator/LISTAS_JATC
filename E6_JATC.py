# Listas
# JATC
import pyfiglet

from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Javier")
print(Fore.YELLOW + titulo + Style.BRIGHT)

print(Fore.GREEN + "Texto en color verde")

# Mostrar un titulo
print("\n --- PROGRAMA 6 ---")

dias = [31,28,31,30, 31, 30, 31, 31, 30, 31, 30, 31]
nombre_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
"Julio", "Agosto", "Septiembre", "Octubre", "Noviembre","Diciembre"]

while True:
    mes = int(input("Introduce un mes 1 - 12 📅:"))
    if mes < 1 or mes > 12:
        print("Error: mes incorrecto ❌.")
    if mes>=1 and mes <= 12: break
print("El mes de", nombre_mes[mes-1], "tiene", dias[mes-1], "dias.")
