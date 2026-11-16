import numpy as np


def suavizar(x, n=5):
    return np.convolve(x, np.ones(n) / n, mode="same")