# Ejercicio 2 - práctica 4: StreamingContext + pprint + detección de inactividad
from pyspark.streaming import StreamingContext
from src.modelo.ejercicios_pract4.config_pract4 import (
    HOST, PUERTO, INTERVALO, UMBRAL_VACIOS, UMBRAL_INICIAL)


def ejercicio2_4(spark, al_recibir=None, host=HOST, puerto=PUERTO, intervalo=INTERVALO,
                 umbral_vacios=UMBRAL_VACIOS, umbral_inicial=UMBRAL_INICIAL) -> dict:
    # Recibe el flujo del socket, lo muestra y lo detiene 

    spark.conf.set("spark.storage.replication", "1")
    sc = spark.sparkContext
    sc.setLogLevel("ERROR")
    ssc = StreamingContext(sc, intervalo)

    lineas = ssc.socketTextStream(host, puerto)
    lineas.pprint()

    estado = {"vacios": 0, "parar": False, "recibio": False,
              "lotes_con_datos": 0, "lotes_vacios": 0, "mensajes": 0}

    def procesar(rdd):
        if rdd.isEmpty():
            estado["vacios"] += 1
            estado["lotes_vacios"] += 1
            umbral = umbral_vacios if estado["recibio"] else umbral_inicial
            if estado["vacios"] >= umbral:
                estado["parar"] = True # se avisa/ se para desde el hilo principal
            return
        estado["vacios"] = 0
        estado["recibio"] = True
        estado["lotes_con_datos"] += 1
        estado["mensajes"] += rdd.count()
        if al_recibir is not None:
            al_recibir(rdd, estado["lotes_con_datos"])

    lineas.foreachRDD(procesar)

    ssc.start()
    while not estado["parar"]:
        ssc.awaitTerminationOrTimeout(1)
    ssc.stop(stopSparkContext=False, stopGraceFully=True)
    return estado
