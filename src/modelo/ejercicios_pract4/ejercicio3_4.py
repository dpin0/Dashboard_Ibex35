# Ejercicio 3 - práctica 4: datos del flujo en un df + fecha y EUR/USD
from pyspark.sql import functions as F
from src.modelo.ejercicios_pract4.config_pract4 import ESQUEMA_MENSAJE, ESQUEMA_TICKS
from src.modelo.ejercicios_pract4.ejercicio1_4 import tipo_cambio_eurusd, fecha_hora_lectura
from src.modelo.ejercicios_pract4.ejercicio2_4 import ejercicio2_4


def consolidar_lote(spark, rdd, n_lote: int, filas: list) -> None:
    #Convierte en DataFrame, añade marca + EUR/USD del momento y guarfa filas en 'filas'

    lectura = fecha_hora_lectura()
    fx = tipo_cambio_eurusd() # consulta/ batch
    df = (spark.read.schema(ESQUEMA_MENSAJE).json(rdd)   
          .withColumn("idx", F.monotonically_increasing_id())
          .withColumn("lote", F.lit(n_lote))
          .withColumn("fecha", F.lit(lectura["fecha"]).cast("date"))
          .withColumn("hora", F.lit(lectura["hora"]))
          .withColumn("dia_semana", F.lit(lectura["dia_semana"]))
          .withColumn("ts_recepcion", F.lit(lectura["ahora"]).cast("timestamp"))
          .withColumn("eurusd", F.lit(fx).cast("double")))
    filas.extend(df.select(*ESQUEMA_TICKS.fieldNames()).collect())


def ejercicio3_4(spark) -> dict:
    filas = []
    sesion = ejercicio2_4(spark, al_recibir=lambda rdd, n: consolidar_lote(spark, rdd, n, filas))
    df = spark.createDataFrame(filas, ESQUEMA_TICKS)
    return {"df": df, "n_filas": len(filas), "sesion": sesion}
