#vista ejercicio 4 - práctica 4

def mostrar_ejercicio4_4(r: dict) -> None:
    print("Ej 4: valores de sesión por empresa (sobre los datos recibidos)")
    r["sesion"].show(40, truncate=False)
