# Ejercicio 5 - práctica 4: limpieza, validación e integración en el delta lake
from pyspark.sql import functions as F
from src.modelo.ejercicios_pract4.ejercicio1_4 import fecha_hora_lectura
from src.modelo.ejercicios_pract4.ejercicio4_4 import calcular_sesion
from src.modelo.ejercicios_pract4.capas_streaming import (
    tickers_conocidos, escribir_bronze, escribir_silver_ticks, integrar_silver_ibex,
    integrar_gold, exportar_gold)


def validar_ticks(df, tickers):
    """Añade `motivo_rechazo` (null si la lectura es válida)."""
    df = df.withColumn("ticker", F.upper(F.trim("ticker")))
    p, h, l, v = F.col("price"), F.col("high"), F.col("low"), F.col("volume")
    motivo = (F.when(F.col("ticker").isNull(), "ticker_nulo")
               .when(~F.col("ticker").isin(tickers), "ticker_desconocido")
               .when(p.isNull() | h.isNull() | l.isNull() | v.isNull(), "valor_nulo")
               .when((p <= 0) | (h <= 0) | (l <= 0), "precio_no_positivo")
               .when(v < 0, "volumen_negativo")
               .when(l > h, "low_mayor_high")
               .when((p < l) | (p > h), "precio_fuera_de_rango"))
    return df.withColumn("motivo_rechazo", motivo)


def ejercicio5_4(spark, df) -> dict:
    id_ejecucion = fecha_hora_lectura()["ahora"].strftime("%Y%m%d%H%M%S")
    validado = validar_ticks(df, tickers_conocidos(spark)).cache()
    validos = validado.filter(F.col("motivo_rechazo").isNull()).drop("motivo_rechazo")

    escribir_bronze(df, id_ejecucion) # BRONZE 
    escribir_silver_ticks(validos, id_ejecucion) # SILVER limpio
    sesion = calcular_sesion(validos) # lecturas -> sesión diaria
    nuevos_silver = integrar_silver_ibex(spark, sesion) # SILVER 
    filas_gold, fechas_gold = integrar_gold(spark, nuevos_silver) # GOLD
    exportar_gold(spark) # parquet para Power BI

    rechazos = (validado.filter(F.col("motivo_rechazo").isNotNull())
                        .groupBy("motivo_rechazo").count().orderBy(F.desc("count")).collect())
    return {"id_ejecucion": id_ejecucion,
            "recibidas": validado.count(), "validas": validos.count(),
            "rechazos": [(r[0], r[1]) for r in rechazos],
            "sesion": sesion, "silver_ibex_nuevas": nuevos_silver.count(),
            "gold_nuevas": filas_gold, "gold_fechas_nuevas": fechas_gold.count()}
