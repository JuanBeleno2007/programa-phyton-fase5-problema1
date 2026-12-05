# -*- coding: utf-8 -*-
"""
Fundamentos de Programación (código 213022) - Fase 5: Evaluación Final POA
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes
en una plataforma digital.

Enunciado: una matriz almacena sesiones de clientes con el formato
[ID del cliente, duración de la sesión en segundos, número de clics].
Se debe evaluar el nivel de compromiso de cada sesión:
  - Alto  : duración > 180 segundos Y clics > 8
  - Bajo  : duración < 60 segundos O clics < 3
  - Medio : cualquier otro caso

Estudiante: Juan Camilo Beleño Benavides
Grupo: 213022A_2204
Programa: Ingeniería Electrónica - CEAD Barrancabermeja
Docente: José del Carmen Gélvez Araque
Lenguaje: Python 3 (sin bibliotecas externas)
"""


# ---------------------------------------------------------------------------
# Datos iniciales: matriz de sesiones. Cada fila representa una sesión con el
# formato [ID del cliente, duración en segundos, número de clics].
# La matriz contiene 6 sesiones (el enunciado exige al menos 5).
# ---------------------------------------------------------------------------
sesiones = [
    [101, 240, 12],   # Alta: más de 180 s y más de 8 clics
    [102, 45, 2],     # Baja: menos de 60 s y menos de 3 clics
    [103, 150, 6],    # Media: no cumple ninguna de las dos reglas anteriores
    [104, 200, 4],    # Media: duración alta pero los clics no superan 8
    [105, 55, 9],     # Baja: la duración es menor de 60 s aunque haya 9 clics
    [106, 300, 15],   # Alta: más de 180 s y más de 8 clics
]


def clasificar_compromiso(duracion, clics):
    """
    Función (módulo solicitado por el problema).
    Recibe la duración de la sesión en segundos y el número de clics,
    y devuelve la clasificación de compromiso como texto:
    "Alto", "Bajo" o "Medio".

    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics (int):    número de clics del cliente en la sesión.
    Retorno:
        str: nivel de compromiso de la sesión.
    """
    # Regla 1: compromiso Alto (se evalúa primero porque es la condición más exigente)
    if duracion > 180 and clics > 8:
        return "Alto"

    # Regla 2: compromiso Bajo (basta con que se cumpla una de las dos faltantes)
    if duracion < 60 or clics < 3:
        return "Bajo"

    # Regla 3: en cualquier otro caso, el compromiso es Medio
    return "Medio"


def mostrar_informe(matriz_sesiones):
    """
    Procedimiento que recorre la matriz, clasifica cada sesión con la función
    anterior y muestra el informe con el ID del cliente y su clasificación.
    Además lleva el conteo total de sesiones por nivel de compromiso.
    """
    # Contadores por nivel de compromiso
    total_alto = 0
    total_medio = 0
    total_bajo = 0

    # Encabezado del informe en consola
    print("=" * 62)
    print("INFORME DE NIVEL DE COMPROMISO DE SESIONES DE CLIENTES")
    print("=" * 62)
    print(f"{'ID Cliente':<12}{'Duración (s)':<15}{'Clics':<9}{'Compromiso':<10}")
    print("-" * 62)

    # Estructura repetitiva: recorre cada fila (cada sesión) de la matriz
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<12}{duracion:<15}{clics:<9}{clasificacion:<10}")

        # Acumulador según la clasificación obtenida
        if clasificacion == "Alto":
            total_alto = total_alto + 1
        elif clasificacion == "Bajo":
            total_bajo = total_bajo + 1
        else:
            total_medio = total_medio + 1

    # Resumen final del informe
    print("-" * 62)
    print(f"Total sesiones evaluadas: {len(matriz_sesiones)}")
    print(f"Compromiso Alto: {total_alto} | "
          f"Compromiso Medio: {total_medio} | "
          f"Compromiso Bajo: {total_bajo}")
    print("=" * 62)


def main():
    """Función principal: punto de entrada del programa."""
    mostrar_informe(sesiones)


# Ejecución del programa
if __name__ == "__main__":
    main()
