#vista ejercicio 1 - práctica 4

def mostrar_ejercicio1_4(r: dict) -> None:
    print("Ej 1")
    print(f"EUR/USD en tiempo real: {r['eurusd']}")
    print(f"Fecha: {r['fecha']} | Hora: {r['hora']} | "
          f"Día de la semana: {r['dia_semana']} ({r['dia_nombre']})")
