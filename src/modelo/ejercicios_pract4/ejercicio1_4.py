# Ejercicio 1 - práctica 4: tipo de cambio EUR/USD y marca temporal
from datetime import datetime
from src.modelo.ejercicios_pract4.config_pract4 import TICKER_FX

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def tipo_cambio_eurusd():
    # Último EUR/USD de yfinance. Devuelve None si no hay conexión o falla la API
    try:
        import yfinance as yf
        return float(yf.Ticker(TICKER_FX).fast_info["last_price"])
    except Exception:
        return None


def fecha_hora_lectura():
    #Fecha (YYYY-MM-DD), hora (HH:MM:SS) y día de la semana (0=lunes) de la lectura
    ahora = datetime.now()
    return {"ahora": ahora,
            "fecha": ahora.strftime("%Y-%m-%d"),
            "hora": ahora.strftime("%H:%M:%S"),
            "dia_semana": ahora.weekday(),
            "dia_nombre": DIAS[ahora.weekday()]}


def ejercicio1_4() -> dict:
    return {"eurusd": tipo_cambio_eurusd(), **fecha_hora_lectura()}
