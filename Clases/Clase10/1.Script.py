#!/usr/bin/env -S uv run

import sys
import numpy as np
import matplotlib.pyplot as plt


def generar(n=200, ruido=0.3):
    rng = np.random.default_rng(42)
    t = np.linspace(0, 10, n)
    return t, np.sin(t) + rng.normal(0, ruido, n)


def suavizar(x, n=5):
    return np.convolve(x, np.ones(n) / n, mode="same")


if __name__ == "__main__":
    ruido = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    t, s = generar(ruido=ruido)
    plt.plot(t, s)
    plt.plot(t, suavizar(s))
    plt.show()

'''
- Funciona con:
    $ uv run 1.Script.py 

- Con python3 1.Script.py? → ModuleNotFoundError. 
- Cómo se lo paso a un compañero?
- `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore`.
- Sólo se incluye el texto al git.
'''