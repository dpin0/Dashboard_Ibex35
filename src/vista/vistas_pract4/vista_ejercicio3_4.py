#vista ejercicio 3 - práctica 4

def mostrar_ejercicio3_4(r: dict, filas: int = 15) -> None:
    print("Ej 3")
    print(f"Lecturas consolidadas en el DataFrame: {r['n_filas']}")
    r["df"].printSchema()
    r["df"].show(filas, truncate=False)
