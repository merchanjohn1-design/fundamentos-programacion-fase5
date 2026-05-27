# =====================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5: Evaluación Final POA
# Problema Seleccionado: Problema 1 - Evaluación de Compromiso de Clientes
# =====================================================================

def evaluar_compromiso(duracion, clics):
    """
    Módulo (Función) para clasificar el nivel de compromiso de una sesión.
    Lógica de negocio:
    - Alto: Duración > 180s AND Clics > 8
    - Bajo: Duración < 60s OR Clics < 3
    - Medio: Cualquier otro caso
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones):
    """
    Procedimiento para recorrer la matriz de datos, invocar la función
    de evaluación y mostrar el informe final por consola.
    """
    print("\n==============================================")
    # Encabezados con formato alineado
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("----------------------------------------------")
    
    # Recorrido de la matriz (Estructura repetitiva)
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo de lógica de negocio
        clasificacion = evaluar_compromiso(duracion, clics)
        
        # Impresión de la fila actual del informe
        print(f"{id_cliente:<15}{clasificacion:<15}")
        
    print("==============================================\n")

def main():
    """
    Función principal que actúa como punto de entrada del programa.
    Contiene los datos iniciales (Matriz) y arranca la ejecución.
    """
    print("--- SISTEMA DE EVALUACIÓN DE COMPROMISO DE SESIONES ---")
    
    # Datos Iniciales: Matriz con 5 filas de datos [ID Cliente, Duración(s), Clics]
    # Se incluyen diferentes casos para validar toda la lógica de negocio
    matriz_sesiones = [
        ["CLI-101", 200, 10],  # Cumple Alto (>180 y >8)
        ["CLI-102", 45,  5],   # Cumple Bajo (<60)
        ["CLI-103", 120, 1],   # Cumple Bajo (<3)
        ["CLI-104", 150, 6],   # Cae en Medio
        ["CLI-105", 250, 4]    # Cae en Medio (no cumple ambas condiciones de Alto)
    ]
    
    # Ejecutar el módulo que procesa e imprime el informe
    generar_informe(matriz_sesiones)

# Buenas prácticas en Python para asegurar la ejecución del bloque principal
if __name__ == "__main__":
    main()