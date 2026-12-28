#vista ejercicio 2 - práctica 4

def mostrar_ejercicio2_4(s: dict) -> None:
    print("Ej 2")
    print(f"Micro-lotes con datos: {s['lotes_con_datos']} | vacíos: {s['lotes_vacios']} "
          f"| mensajes recibidos: {s['mensajes']}")
    print("Flujo inactivo -> ssc.stop() ejecutado" if s["parar"] else "Flujo detenido")
