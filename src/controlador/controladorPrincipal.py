# Práctica 1
from src.modelo.SparkSession import create_spark_session

from src.modelo.ejercicios_pract1.ejercicio1_a import descargar_historico
from src.modelo.ejercicios_pract1.ejercicio1_b import historico_ibex, descargar_ibex
from src.vista.vistas_pract1.vista_ejercicio1_a import admite_nulos_1a
from src.vista.vistas_pract1.vista_ejercicio1_b import mostrar_inicio_1b, mostrar_omitidos,mostrar_resultado_1b
from src.modelo.ejercicios_pract1.ejercicio1_c import leer_1c
from src.vista.vistas_pract1.vista_ejercicio1_c import mostrar_ejercicio_1c


from src.modelo.ejercicios_pract1.ejercicio2_a import ejercicio2a
from src.modelo.ejercicios_pract1.ejercicio2_b import ejercicio2b, RUTA_BRONZE_SENTIMIENTO
from src.modelo.ejercicios_pract1.ejercicio2_c import ejercicio2c
from src.modelo.ejercicios_pract1.ejercicio3 import ejercicio3
from src.modelo.ejercicios_pract1.ejercicio4 import ejercicio4
from src.modelo.ejercicios_pract1.ejercicio5_a import ejercicio5a
from src.modelo.ejercicios_pract1.ejercicio5_b import ejercicio5b
from src.modelo.ejercicios_pract1.ejercicio5_c import ejercicio5c
from src.modelo.ejercicios_pract1.ejercicio5_d import ejercicio5d
from src.modelo.ejercicios_pract1.ejercicio6 import ejercicio6
from src.modelo.ejercicios_pract1.ejercicio8 import ejercicio8
from src.modelo.ejercicios_pract1.ejercicio9 import ejercicio9
from src.modelo.ejercicios_pract1.ejercicio10 import ejercicio10
from src.modelo.ejercicios_pract1.ejercicio11 import ejercicio11
from src.modelo.ejercicios_pract1.ejercicio12 import ejercicio12
from src.modelo.ejercicios_pract1.ejercicio13 import ejercicio13


from src.vista.vistas_pract1.vista_ejercicio2_a import mostrar_ejercicio_2a
from src.vista.vistas_pract1.vista_ejercicio2_b import mostrar_ejercicio_2b
from src.vista.vistas_pract1.vista_ejercicio2_c import mostrar_ejercicio_2c
from src.vista.vistas_pract1.vista_ejercicio3 import mostrar_ejercicio_3
from src.vista.vistas_pract1.vista_ejercicio4 import mostrar_ejercicio_4
from src.vista.vistas_pract1.vista_ejercicio5_a import mostrar_ejercicio_5a
from src.vista.vistas_pract1.vista_ejercicio5_b import mostrar_ejercicio_5b
from src.vista.vistas_pract1.vista_ejercicio5_c import mostrar_ejercicio_5c
from src.vista.vistas_pract1.vista_ejercicio5_d import mostrar_ejercicio_5d
from src.vista.vistas_pract1.vista_ejercicio6 import mostrar_ejercicio_6
from src.vista.vistas_pract1.vista_ejercicio8 import mostrar_ejercicio_8
from src.vista.vistas_pract1.vista_ejercicio9 import mostrar_ejercicio_9
from src.vista.vistas_pract1.vista_ejercicio10 import mostrar_ejercicio_10
from src.vista.vistas_pract1.vista_ejercicio11 import mostrar_ejercicio_11
from src.vista.vistas_pract1.vista_ejercicio12 import mostrar_ejercicio_12
from src.vista.vistas_pract1.vista_ejercicio13 import mostrar_ejercicio_13


# Práctica 3

from src.modelo.ejercicios_pract3.ejercicio1_3 import ejercicio1_3
from src.modelo.ejercicios_pract3.ejercicio2_3 import ejercicio2_3
from src.modelo.ejercicios_pract3.ejercicio3_3 import recuperar_runs_ordenadas
from src.modelo.ejercicios_pract3.ejercicio4_3 import ejercicio4_3
from src.modelo.ejercicios_pract3.ejercicio5_3 import ejercicio5_3
from src.modelo.ejercicios_pract3.ejercicio6_3 import ejercicio6_3
from src.modelo.ejercicios_pract3.ejercicio7_3 import ejercicio7_3
from src.modelo.ejercicios_pract3.ejercicio8_3 import ejercicio8_3
from src.modelo.ejercicios_pract3.ejercicio9_3 import ejercicio9_3

from src.vista.vistas_pract3.vista_ejercicio1_3 import mostrar_ejercicio1_3
from src.vista.vistas_pract3.vista_ejercicio2_3 import mostrar_ejercicio2_3
from src.vista.vistas_pract3.vista_ejercicio3_3 import mostrar_ejercicio3_3
from src.vista.vistas_pract3.vista_ejercicio4_3 import mostrar_ejercicio4_3
from src.vista.vistas_pract3.vista_ejercicio5_3 import mostrar_ejercicio5_3
from src.vista.vistas_pract3.vista_ejercicio6_3 import mostrar_ejercicio6_3
from src.vista.vistas_pract3.vista_ejercicio7_3 import mostrar_ejercicio7_3
from src.vista.vistas_pract3.vista_ejercicio8_3 import mostrar_ejercicio8_3
from src.vista.vistas_pract3.vista_ejercicio9_3 import mostrar_ejercicio9_3

# Práctica 4

from src.modelo.ejercicios_pract4.ejercicio1_4 import ejercicio1_4
from src.modelo.ejercicios_pract4.ejercicio3_4 import ejercicio3_4
from src.modelo.ejercicios_pract4.ejercicio4_4 import ejercicio4_4
from src.modelo.ejercicios_pract4.ejercicio5_4 import ejercicio5_4

from src.vista.vistas_pract4.vista_ejercicio1_4 import mostrar_ejercicio1_4
from src.vista.vistas_pract4.vista_ejercicio2_4 import mostrar_ejercicio2_4
from src.vista.vistas_pract4.vista_ejercicio3_4 import mostrar_ejercicio3_4
from src.vista.vistas_pract4.vista_ejercicio4_4 import mostrar_ejercicio4_4
from src.vista.vistas_pract4.vista_ejercicio5_4 import mostrar_ejercicio5_4


def ControladorPrincipal():
    print(">>> Controlador iniciado")
    spark_session = create_spark_session()
    try:

        #PRÁCTICA 1    
        '''
        # Ejercicio 1a 
        admite_nulos_1a()

        # Ejercicio 1b
        mostrar_inicio_1b()
        df_bronze = historico_ibex(spark_session)
        mostrar_resultado_1b(df_bronze)
        
        # Ejercicio 1c
        df_completo, df_det = leer_1c(spark_session)
        mostrar_ejercicio_1c(df_completo, df_det)

        # Ejercicio 2a
        df_sentimiento = ejercicio2a(spark_session)
        mostrar_ejercicio_2a(df_sentimiento)

        # Ejercicio 2b
        n_filas = ejercicio2b(df_sentimiento)
        mostrar_ejercicio_2b(n_filas, RUTA_BRONZE_SENTIMIENTO)

        # Ejercicio 2c
        antes, despues = ejercicio2c(spark_session, df_sentimiento)
        mostrar_ejercicio_2c(antes, despues)

        # Ejercicio 3
        resultados_3 = ejercicio3(spark_session)
        mostrar_ejercicio_3(resultados_3)

        # Ejercicio 4
        nuevos = descargar_ibex(spark_session, "2026-10-02", "2026-11-11")
        resultados_4 = ejercicio4(spark_session, nuevos)
        mostrar_ejercicio_4(resultados_4)
        
        # Ejercicio 5a
        resultados_5a = ejercicio5a(spark_session)
        mostrar_ejercicio_5a(resultados_5a)
        
        # Ejercicio 5b
        resultados_5b = ejercicio5b(spark_session)
        mostrar_ejercicio_5b(resultados_5b)
        
        # Ejercicio 5c
        resultados_5c = ejercicio5c(spark_session)
        mostrar_ejercicio_5c(resultados_5c)

        # Ejercicio 5d
        resultados_5d = ejercicio5d(spark_session, resultados_5a["version_antes"])
        mostrar_ejercicio_5d(resultados_5d)

        # Ejercicio 6
        resultados_6  = ejercicio6(spark_session, resultados_4["version_tras_1"], resultados_4["filas_tras_1"])
        mostrar_ejercicio_6(resultados_6)

        # Ejercicio 7 en el pdf

        # Ejercicio 8 -> justificación en el pdf
        resultados_8 = ejercicio8(spark_session)
        mostrar_ejercicio_8(resultados_8)

        # Ejercicio 9
        resultados_9 = ejercicio9(spark_session)
        mostrar_ejercicio_9(resultados_9)
        
        # Ejercicio 10
        resultados_10 = ejercicio10(spark_session)
        mostrar_ejercicio_10(resultados_10)
        
        # Ejercicio 11 -> justificación en el pdf
        resultados_11 = ejercicio11(spark_session)
        mostrar_ejercicio_11(resultados_11)
        
        # Ejercicio 12 -> justificación en el pdf
        resultados_12 = ejercicio12(spark_session)
        mostrar_ejercicio_12(resultados_12)
        
        # Ejercicio 13
        resultados_13 = ejercicio13(spark_session)
        mostrar_ejercicio_13(resultados_13)
        
    #PRÁCTICA 3
        
        from src.modelo.leer_gold import cargar_apertura_cierre

        df_3 = cargar_apertura_cierre(spark_session).cache()
        
        # Ejercicio 1
        resultados1_3 = ejercicio1_3(df_3, ks=range(2, 9))
        mostrar_ejercicio1_3(resultados1_3)

        # Ejercicio 2
        resultados2_3 = ejercicio2_3(df_3)
        mostrar_ejercicio2_3(resultados2_3)

        # Ejercicio 3
        resultados3_3 = recuperar_runs_ordenadas()
        mostrar_ejercicio3_3(resultados3_3)

        # Ejercicio 4
        resultados4_3 = ejercicio4_3(spark_session, k=3, version=1)
        mostrar_ejercicio4_3(resultados4_3)

        # Ejercicio 5
        resultados5_3 = ejercicio5_3(spark_session)
        mostrar_ejercicio5_3(resultados5_3)
        
        # Ejercicio 6
        resultados6_3 = ejercicio6_3(spark_session)
        mostrar_ejercicio6_3(resultados6_3)

        # Ejercicio 7
        resultados7_3 = ejercicio7_3(spark_session)
        mostrar_ejercicio7_3(resultados7_3)

        # Ejercicio 8
        resultados8_3 = ejercicio8_3(spark_session)
        mostrar_ejercicio8_3(resultados8_3)

        # Ejercicio 9
        resultados9_3 = ejercicio9_3(spark_session)
        mostrar_ejercicio9_3(resultados9_3)
        '''
        
    # PRÁCTICA 4 (arrancar antes `python data/datos.py` en otro terminal)
        
        # Ejercicio 1
        resultados1_4 = ejercicio1_4()
        mostrar_ejercicio1_4(resultados1_4)
        
        # Ejercicios 2 y 3 (misma sesión de streaming (pprint + inactividad + consolidación))
        resultados3_4 = ejercicio3_4(spark_session)
        mostrar_ejercicio2_4(resultados3_4["sesion"])
        mostrar_ejercicio3_4(resultados3_4)
        
        if resultados3_4["n_filas"] == 0:
            print("No se recibieron datos: ¿está datos.py en marcha?")
        else:
            # Ejercicio 4
            mostrar_ejercicio4_4(ejercicio4_4(resultados3_4["df"]))
        
            # Ejercicio 5
            mostrar_ejercicio5_4(ejercicio5_4(spark_session, resultados3_4["df"]))
    
        print("FIN")
            
    finally:
        spark_session.stop()


if __name__ == "__main__":
    ControladorPrincipal()

