# Escritura de los datos de streaming en las capas del data lake (bronze / silver / gold)
from pyspark.sql import functions as F
from src.modelo.funciones_delta import (
    leer_delta, anti_join, clave_fecha, sentimiento_por_sector_dia, rellenar_sentimiento,
    anadir_calculos, construir_dim_fecha, exportar_parquet,
    RUTA_SILVER_IBEX, RUTA_SILVER_SENTIMIENTO, RUTA_SILVER_EMPRESAS,
    RUTA_GOLD_HECHO, RUTA_GOLD_DIM_EMPRESA, RUTA_GOLD_DIM_FECHA, RUTA_EXPORT)
from src.modelo.ejercicios_pract4.config_pract4 import RUTA_BRONZE_STREAMING, RUTA_SILVER_STREAMING


def materializar(spark, df):
    """Fija el resultado en memoria. Evita que, tras escribir en la tabla de la que
    sale el DataFrame, Spark lo vuelva a evaluar y salga vacío."""
    return spark.createDataFrame(df.collect(), df.schema)


def anexar(df, ruta):
    df.write.format("delta").mode("append").save(ruta)


def tickers_conocidos(spark):
    return [r[0] for r in leer_delta(spark, RUTA_SILVER_EMPRESAS).select("Ticker").collect()]


def escribir_bronze(df, id_ejecucion):
    """Bronze: todo lo recibido, tal cual (incluidos nulos e incoherentes)."""
    anexar(df.withColumn("id_ejecucion", F.lit(id_ejecucion)), RUTA_BRONZE_STREAMING)


def escribir_silver_ticks(df_validos, id_ejecucion):
    """Silver (lecturas): solo lecturas válidas."""
    anexar(df_validos.withColumn("id_ejecucion", F.lit(id_ejecucion)), RUTA_SILVER_STREAMING)


def integrar_silver_ibex(spark, sesion):
    """Silver (diario): añade las sesiones nuevas a silver/ibex con su mismo esquema."""
    nuevos = sesion.select(F.col("ticker").alias("Ticker"), F.col("fecha").alias("Fecha"),
                           "Open", "High", "Low", "Close", "Volume",
                           F.lit(0.0).alias("Dividends"), F.lit(0.0).alias("Stock_Splits"))
    nuevos = materializar(spark, anti_join(nuevos, leer_delta(spark, RUTA_SILVER_IBEX),
                                           ["Ticker", "Fecha"]))
    if nuevos.count():
        anexar(nuevos, RUTA_SILVER_IBEX)
    return nuevos


def integrar_gold(spark, nuevos_silver):
    """Gold: inserta en fact_cotizaciones (con sentimiento y cálculos) y dim_fecha."""
    cols = ["Ticker", "FechaKey", "Open", "High", "Low", "Close", "Volume",
            "Dividends", "Stock_Splits", "Sentimiento"]
    existente = leer_delta(spark, RUTA_GOLD_HECHO)
    sectores = leer_delta(spark, RUTA_GOLD_DIM_EMPRESA).select("Ticker", "Sector")
    sentimiento = sentimiento_por_sector_dia(leer_delta(spark, RUTA_SILVER_SENTIMIENTO))

    nuevos = (clave_fecha(nuevos_silver)
              .join(sectores, "Ticker", "left")
              .join(sentimiento, ["Sector", "Fecha"], "left")
              .select(*cols))
    nuevos = anti_join(nuevos, existente, ["Ticker", "FechaKey"])

    # los cálculos (variación, media móvil) necesitan el histórico anterior
    completo = anadir_calculos(rellenar_sentimiento(existente.select(*cols).unionByName(nuevos)))
    filas = materializar(spark, completo.join(nuevos.select("Ticker", "FechaKey"),
                                              ["Ticker", "FechaKey"], "left_semi")
                                        .select(*existente.columns))
    fechas = materializar(spark, anti_join(construir_dim_fecha(nuevos_silver),
                                           leer_delta(spark, RUTA_GOLD_DIM_FECHA), ["FechaKey"]))
    if filas.count():
        anexar(filas, RUTA_GOLD_HECHO)
    if fechas.count():
        anexar(fechas, RUTA_GOLD_DIM_FECHA)
    return filas, fechas


def exportar_gold(spark):
    """Refresca los parquet de data/export/gold que lee Power BI."""
    exportar_parquet(leer_delta(spark, RUTA_GOLD_HECHO), f"{RUTA_EXPORT}/fact_cotizaciones")
    exportar_parquet(leer_delta(spark, RUTA_GOLD_DIM_FECHA), f"{RUTA_EXPORT}/dim_fecha")
