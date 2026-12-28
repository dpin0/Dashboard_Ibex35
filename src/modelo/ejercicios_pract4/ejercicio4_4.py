# Ejercicio 4 - práctica 4: Open y valores de sesión por empresa
from pyspark.sql import functions as F


def calcular_sesion(df):
    #fila por (empresa, día). Orden de llegada = (lote, idx). Ignora lecturas de precio nulo
    orden = F.struct("lote", "idx")
    base = df.filter(F.col("ticker").isNotNull() & F.col("price").isNotNull())
    return (base.groupBy("ticker", "fecha")
                .agg(F.min_by("price", orden).alias("Open"),
                     F.max("high").alias("High"),
                     F.min("low").alias("Low"),
                     F.max_by("price", orden).alias("Close"),
                     F.sum("volume").alias("Volume"),
                     F.count("*").alias("n_lecturas"))
                .orderBy("ticker", "fecha"))


def ejercicio4_4(df) -> dict:
    return {"sesion": calcular_sesion(df)}
