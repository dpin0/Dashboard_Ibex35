#vista ejercicio 5 - práctica 4

def mostrar_ejercicio5_4(r: dict) -> None:
    print("Ej 5: limpieza, validación e integración en el data lake")
    print(f"Lecturas recibidas: {r['recibidas']} | válidas: {r['validas']} | "
          f"rechazadas: {r['recibidas'] - r['validas']}")
    for motivo, n in r["rechazos"]:
        print(f"  {motivo}: {n}")
    print("Sesión diaria calculada con las lecturas válidas:")
    r["sesion"].show(40, truncate=False)
    print(f"Bronze (streaming) y silver (streaming): lecturas anexadas [ejecución {r['id_ejecucion']}]")
    print(f"Silver ibex: {r['silver_ibex_nuevas']} filas nuevas")
    print(f"Gold fact_cotizaciones: {r['gold_nuevas'].count()} filas nuevas | "
          f"dim_fecha: {r['gold_fechas_nuevas']} filas nuevas")
    r["gold_nuevas"].show(40, truncate=False)
