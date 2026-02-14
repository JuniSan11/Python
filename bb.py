from colorama import Fore, init
init(autoreset=True)

votos = [0,0,0,0,0,0,0,0,0,0]
blanco = 0
nulo = 0

op = "S"

while op == "S":
    print(Fore.CYAN + "Nueva acta")
    
    for i in range(10):
        votos[i] += int(input("Lista " + str(i+1) + ": "))
    
    blanco += int(input("Blanco: "))
    nulo += int(input("Nulo: "))
    
    op = input("¿Continuar S/N?: ").upper()

total = 0
for x in votos:
    total += x

print(Fore.GREEN + "\nRESULTADOS")

for i in range(10):
    if total > 0:
        p = votos[i] * 100 / total
    else:
        p = 0
    print("Lista", i+1, ":", votos[i], "-", round(p,2), "%")

print("Blanco:", blanco)
print("Nulo:", nulo)
