#!/usr/bin/env python3

"""Programa de carga de personas (nombre, edad, nota).

Al finalizar, muestra:
  1) Lista de personas en el orden ingresado.
  2) Lista ordenada por nota (mayor a menor).
  3) Promedio general de notas.

Para finalizar la carga, ingresa "terminar" o "finalizar" como nombre.
"""


def pedir_texto(prompt: str) -> str:
    return input(prompt).strip()


def imprimir_personas(titulo: str, lista: list[tuple[str, int, float]]) -> None:
    print(f"\n=== {titulo} ===")
    if not lista:
        print("No hay personas cargadas.")
        return

    for idx, (nombre, edad, nota) in enumerate(lista, start=1):
        print(f"{idx}. Nombre: {nombre} | Edad: {edad} | Nota: {nota}")


def calcular_promedio(lista: list[tuple[str, int, float]]) -> float:
    if not lista:
        return 0.0
    return sum(nota for _, _, nota in lista) / len(lista)


def main() -> None:
    print("=== Sistema de carga de personas ===")
    print('Ingresa los datos de cada persona. Para finalizar, escribe "terminar" o "finalizar" como nombre.\n')

    personas: list[tuple[str, int, float]] = []

    while True:
        nombre = pedir_texto('Nombre: ')
        if not nombre:
            print('El nombre no puede estar vacío. Intenta de nuevo.')
            continue

        if nombre.lower() in {'terminar', 'finalizar'}:
            break

        edad_raw = pedir_texto('Edad: ')
        try:
            edad = int(edad_raw)
            if edad <= 0:
                raise ValueError
        except ValueError:
            print('Edad inválida. Ingresa un número entero mayor a 0.')
            continue

        nota_raw = pedir_texto('Nota (0-10): ')
        try:
            nota = float(nota_raw)
            if nota < 0 or nota > 10:
                raise ValueError
        except ValueError:
            print('Nota inválida. Debe ser un número entre 0 y 10.')
            continue

        personas.append((nombre, edad, nota))
        print('Persona agregada.\n')

    imprimir_personas('Listado de personas (orden de carga)', personas)
    ordenadas = sorted(personas, key=lambda item: item[2], reverse=True)
    imprimir_personas('Listado ordenado por nota (mayor a menor)', ordenadas)

    promedio = calcular_promedio(personas)
    print(f"\nPromedio de notas general: {promedio:.2f}")
    print('\nFin del programa.')


if __name__ == '__main__':
    main()
