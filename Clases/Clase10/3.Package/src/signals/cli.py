import sys

import matplotlib.pyplot as plt

from . import seno, ruido, media_movil, graficar


def main():
    sigma = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    t, s = seno()
    s = ruido(s, sigma)
    graficar(t, s, media_movil(s), etiquetas=["señal", "suavizada"])
    plt.show()
