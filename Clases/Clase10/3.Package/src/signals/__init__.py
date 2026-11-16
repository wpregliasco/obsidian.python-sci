"""signals: generación, filtrado, graficado y guardado de señales 1D."""

from .generadores import seno, cuadrada, ruido
from .filtros import media_movil, mediana
from .archivos import guardar_csv, leer_csv
from .graficos import graficar, guardar_figura

__version__ = "0.1.0"

__all__ = [
    "seno",
    "cuadrada",
    "ruido",
    "media_movil",
    "mediana",
    "guardar_csv",
    "leer_csv",
    "graficar",
    "guardar_figura",
]
