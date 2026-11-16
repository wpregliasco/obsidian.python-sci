import numpy as np


def seno(n=200, t_max=10.0, frecuencia=1.0):
    """Devuelve (t, s) con s = sin(2π·f·t)."""
    t = np.linspace(0, t_max, n)
    return t, np.sin(2 * np.pi * frecuencia * t)


def cuadrada(n=200, t_max=10.0, frecuencia=1.0):
    """Devuelve (t, s) con una onda cuadrada de amplitud ±1."""
    t, s = seno(n, t_max, frecuencia)
    return t, np.where(s >= 0, 1.0, -1.0)


def ruido(s, sigma=0.3, semilla=42):
    """Suma ruido gaussiano de desvío `sigma` a la señal `s`."""
    rng = np.random.default_rng(semilla)
    return s + rng.normal(0, sigma, len(s))
