"""
Mini sistema de produccion rural
Semana 8 - Ejercicios practicos de logica y resolucion de problemas

Este programa permite registrar la produccion de leche, maiz y huevos durante varios dias.
Luego calcula totales, promedios y genera alertas si la produccion promedio es baja.

El codigo esta escrito de manera sencilla para que los estudiantes puedan leerlo,
ejecutarlo, comprenderlo y mejorarlo.
"""


def pedir_numero_positivo(mensaje):
    """
    Pide un numero al usuario y valida que no sea negativo.

    Parametro:
        mensaje: texto que se muestra al usuario.

    Retorna:
        Un numero decimal mayor o igual a cero.
    """
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: el valor no puede ser negativo. Intente de nuevo.")
            else:
                return valor
        except ValueError:
            print("Error: debe ingresar un numero valido. Intente de nuevo.")


def registrar_produccion(dias):
    """
    Registra la produccion de leche, maiz y huevos durante una cantidad de dias.

    Parametro:
        dias: numero de dias que se van a registrar.

    Retorna:
        total_leche, total_maiz y total_huevos.
    """
    total_leche = 0
    total_maiz = 0
    total_huevos = 0

    for dia in range(1, dias + 1):
        print("\nDia", dia)
        leche = pedir_numero_positivo("Ingrese litros de leche producidos: ")
        maiz = pedir_numero_positivo("Ingrese kilos de maiz cosechados: ")
        huevos = pedir_numero_positivo("Ingrese cantidad de huevos recolectados: ")

        total_leche = total_leche + leche
        total_maiz = total_maiz + maiz
        total_huevos = total_huevos + huevos

    return total_leche, total_maiz, total_huevos


def mostrar_reporte(dias, total_leche, total_maiz, total_huevos):
    """
    Calcula promedios y muestra el reporte final.
    Tambien genera alertas si los promedios son bajos.
    """
    promedio_leche = total_leche / dias
    promedio_maiz = total_maiz / dias
    promedio_huevos = total_huevos / dias

    print("\n==============================")
    print("REPORTE FINAL DE PRODUCCION")
    print("==============================")
    print("Dias registrados:", dias)
    print("Total de leche:", total_leche, "litros")
    print("Promedio diario de leche:", promedio_leche, "litros")
    print("Total de maiz:", total_maiz, "kilos")
    print("Promedio diario de maiz:", promedio_maiz, "kilos")
    print("Total de huevos:", total_huevos, "unidades")
    print("Promedio diario de huevos:", promedio_huevos, "unidades")

    print("\nAlertas:")
    if promedio_leche < 8:
        print("- Alerta: la produccion promedio de leche es baja.")
    else:
        print("- La produccion promedio de leche es adecuada.")

    if promedio_maiz < 20:
        print("- Alerta: la produccion promedio de maiz es baja.")
    else:
        print("- La produccion promedio de maiz es adecuada.")

    if promedio_huevos < 10:
        print("- Alerta: la produccion promedio de huevos es baja.")
    else:
        print("- La produccion promedio de huevos es adecuada.")


def main():
    """
    Funcion principal del programa.
    Organiza el flujo completo de ejecucion.
    """
    print("MINI SISTEMA DE PRODUCCION RURAL")
    print("Este programa registra leche, maiz y huevos durante varios dias.")

    dias = int(pedir_numero_positivo("\nIngrese la cantidad de dias a registrar: "))

    if dias == 0:
        print("No se puede calcular produccion con cero dias.")
        return

    total_leche, total_maiz, total_huevos = registrar_produccion(dias)
    mostrar_reporte(dias, total_leche, total_maiz, total_huevos)


if __name__ == "__main__":
    main()