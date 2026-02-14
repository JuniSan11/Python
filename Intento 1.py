"""
Sistema de Digitación de Votos - Elecciones Municipales
Curso Online de Python - Instructor: Edgard Lucho
Alumno: [Tu Nombre]
"""

from colorama import Fore, Back, Style, init

# Inicializar colorama
init(autoreset=True)

def mostrar_titulo():
    """Muestra el título del sistema"""
    print("\n" + "="*60)
    print(Fore.CYAN + Style.BRIGHT + "SISTEMA DE DIGITACIÓN DE VOTOS - ELECCIONES MUNICIPALES")
    print(Fore.CYAN + "Provincia de Lima")
    print("="*60 + "\n")

def ingresar_acta():
    """Permite ingresar los votos de un acta"""
    print(Fore.YELLOW + "\n--- NUEVA ACTA ---")
    votos = {}
    
    # Ingresar votos para las 10 listas
    for lista in range(1, 11):
        while True:
            try:
                voto = int(input(Fore.WHITE + f"Lista {lista:2d}: "))
                if voto < 0:
                    print(Fore.RED + "Error: No se permiten valores negativos")
                    continue
                votos[lista] = voto
                break
            except ValueError:
                print(Fore.RED + "Error: Ingrese un número válido")
    
    # Ingresar votos en blanco
    while True:
        try:
            voto = int(input(Fore.WHITE + "Votos en BLANCO (11): "))
            if voto < 0:
                print(Fore.RED + "Error: No se permiten valores negativos")
                continue
            votos[11] = voto
            break
        except ValueError:
            print(Fore.RED + "Error: Ingrese un número válido")
    
    # Ingresar votos nulos
    while True:
        try:
            voto = int(input(Fore.WHITE + "Votos NULOS (12): "))
            if voto < 0:
                print(Fore.RED + "Error: No se permiten valores negativos")
                continue
            votos[12] = voto
            break
        except ValueError:
            print(Fore.RED + "Error: Ingrese un número válido")
    
    return votos

def continuar_digitacion():
    """Pregunta si se desea continuar con la digitación"""
    while True:
        respuesta = input(Fore.CYAN + "\n¿Desea continuar [S|N]?: ").strip().upper()
        if respuesta in ['S', 'N']:
            return respuesta == 'S'
        print(Fore.RED + "Error: Ingrese 'S' para Sí o 'N' para No")

def mostrar_resultados(votos_totales):
    """Muestra los resultados en orden descendente"""
    # Calcular votos válidos (listas 1-10)
    votos_validos = sum(votos_totales[i] for i in range(1, 11))
    votos_blanco = votos_totales[11]
    votos_nulos = votos_totales[12]
    votos_emitidos = votos_validos + votos_blanco + votos_nulos
    
    # Crear lista de resultados para las listas 1-10
    resultados = []
    for lista in range(1, 11):
        votos = votos_totales[lista]
        if votos_validos > 0:
            porcentaje_validos = (votos / votos_validos) * 100
            porcentaje_emitidos = (votos / votos_emitidos) * 100
        else:
            porcentaje_validos = 0
            porcentaje_emitidos = 0
        resultados.append((lista, votos, porcentaje_validos, porcentaje_emitidos))
    
    # Ordenar por cantidad de votos descendente
    resultados.sort(key=lambda x: x[1], reverse=True)
    
    # Mostrar resultados
    print("\n" + "="*80)
    print(Fore.GREEN + Style.BRIGHT + "RESULTADOS DE LAS ELECCIONES MUNICIPALES")
    print("="*80 + "\n")
    
    # Encabezado de la tabla
    print(Fore.YELLOW + Style.BRIGHT + 
          f"{'ORGANIZACIÓN POLÍTICA':^25} {'TOTAL':>10} {'% VOTOS VÁLIDOS':>18} {'% VOTOS EMITIDOS':>18}")
    print("-"*80)
    
    # Mostrar resultados de cada lista
    for lista, votos, porc_validos, porc_emitidos in resultados:
        print(Fore.WHITE + 
              f"{lista:^25} {votos:>10} {porc_validos:>17.2f}% {porc_emitidos:>17.0f}%")
    
    # Línea separadora
    print("-"*80)
    
    # Total votos válidos
    if votos_validos > 0:
        porc_validos_emitidos = (votos_validos / votos_emitidos) * 100
    else:
        porc_validos_emitidos = 0
    
    print(Fore.CYAN + Style.BRIGHT + 
          f"{'TOTAL DE VOTOS VÁLIDOS':^25} {votos_validos:>10} {100.00:>17.2f}% {porc_validos_emitidos:>17.0f}%")
    
    # Votos en blanco
    if votos_emitidos > 0:
        porc_blanco = (votos_blanco / votos_emitidos) * 100
    else:
        porc_blanco = 0
    print(Fore.MAGENTA + 
          f"{'VOTOS EN BLANCO':25} {'11':>10} {votos_blanco:>10} {porc_blanco:>17.0f}%")
    
    # Votos nulos
    if votos_emitidos > 0:
        porc_nulos = (votos_nulos / votos_emitidos) * 100
    else:
        porc_nulos = 0
    print(Fore.MAGENTA + 
          f"{'VOTOS NULOS':25} {'12':>10} {votos_nulos:>10} {porc_nulos:>17.0f}%")
    
    # Total votos emitidos
    print("-"*80)
    print(Fore.GREEN + Style.BRIGHT + 
          f"{'TOTAL DE VOTOS EMITIDOS':^25} {votos_emitidos:>10} {100:>35}%")
    print("="*80 + "\n")

def main():
    """Función principal del programa"""
    mostrar_titulo()
    
    # Inicializar contadores
    votos_totales = {i: 0 for i in range(1, 13)}
    num_actas = 0
    
    # Proceso de digitación
    while True:
        num_actas += 1
        print(Fore.GREEN + f"\nACTA #{num_actas}")
        
        votos_acta = ingresar_acta()
        
        # Acumular votos
        for lista, votos in votos_acta.items():
            votos_totales[lista] += votos
        
        if not continuar_digitacion():
            break
    
    # Mostrar resultados finales
    if num_actas > 0:
        mostrar_resultados(votos_totales)
        print(Fore.CYAN + f"Total de actas procesadas: {num_actas}")
    else:
        print(Fore.RED + "No se procesaron actas.")
    
    print(Fore.GREEN + "\n¡Gracias por usar el sistema!")
    print(Fore.YELLOW + "Instructor: Edgard Lucho - eluchol@uni.edu.pe\n")

if __name__ == "__main__":
    main()