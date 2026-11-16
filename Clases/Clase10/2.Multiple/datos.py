import numpy as np


def generar(n=200, ruido=0.3):
    rng = np.random.default_rng(42)
    t = np.linspace(0, 10, n)
    return t, np.sin(t) + rng.normal(0, ruido, n)