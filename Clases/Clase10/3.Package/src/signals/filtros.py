import numpy as np


def media_movil(x, n=5):
    """Suaviza `x` promediando ventanas de `n` muestras."""
    return np.convolve(x, np.ones(n) / n, mode="same")


def mediana(x, n=5):
    """Suaviza `x` con la mediana de ventanas de `n` muestras."""
    ventanas = np.lib.stride_tricks.sliding_window_view(np.pad(x, n // 2, mode="edge"), n)
    return np.median(ventanas, axis=1)[: len(x)]


def pasa_bajos(x, corte, fs):
    """Filtro pasa bajos con frecuencia de corte `corte` (Hz) y muestreo `fs` (Hz)."""
    raise NotImplementedError("Pendiente: filtro pasa bajos")
