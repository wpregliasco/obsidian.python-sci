import numpy as np


def guardar_csv(ruta, t, s):
    """Guarda las columnas t, s en un CSV con encabezado."""
    np.savetxt(ruta, np.column_stack([t, s]), delimiter=",", header="t,s", comments="")


def leer_csv(ruta):
    """Lee un CSV generado por `guardar_csv` y devuelve (t, s)."""
    datos = np.loadtxt(ruta, delimiter=",", skiprows=1)
    return datos[:, 0], datos[:, 1]


def leer_json(ruta):
    """Lee una señal desde un JSON {"t": [...], "s": [...]}."""
    raise NotImplementedError("Pendiente: lectura de JSON")
