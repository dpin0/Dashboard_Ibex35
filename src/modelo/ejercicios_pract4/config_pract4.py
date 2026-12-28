# Configuración de la práctica 4 (streaming)
from pyspark.sql.types import (StructType, StructField, StringType, DoubleType,
                               LongType, IntegerType, DateType, TimestampType)

HOST = "localhost"
PUERTO = 8080
INTERVALO = 5          # segundos por micro-lote
UMBRAL_VACIOS = 3      # micro-lotes vacíos seguidos (tras recibir datos) para dar el flujo por terminado
UMBRAL_INICIAL = 12    # tolerancia mientras todavía no ha llegado ningún dato (por si datos.py tarda)
TICKER_FX = "EURUSD=X"

RUTA_BRONZE_STREAMING = "data/lake/bronze/streaming"
RUTA_SILVER_STREAMING = "data/lake/silver/streaming"

# Mensaje tal y como llega por el socket (una línea JSON)
ESQUEMA_MENSAJE = StructType([
    StructField("ticker", StringType(), True),
    StructField("price", DoubleType(), True),
    StructField("high", DoubleType(), True),
    StructField("low", DoubleType(), True),
    StructField("volume", LongType(), True),
])

# Mensaje + metadatos de recepción (Ej3)
ESQUEMA_TICKS = StructType(ESQUEMA_MENSAJE.fields + [
    StructField("idx", LongType(), True),          # posición dentro del micro-lote
    StructField("lote", IntegerType(), True),      # nº de micro-lote
    StructField("fecha", DateType(), True),
    StructField("hora", StringType(), True),
    StructField("dia_semana", IntegerType(), True),  # 0=lunes
    StructField("ts_recepcion", TimestampType(), True),
    StructField("eurusd", DoubleType(), True),
])
