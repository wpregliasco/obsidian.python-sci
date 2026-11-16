import matplotlib.pyplot as plt


def graficar(t, *senales, etiquetas=None):
    """Grafica una o más señales contra `t` y devuelve la figura."""
    fig, ax = plt.subplots()
    for i, s in enumerate(senales):
        ax.plot(t, s, label=etiquetas[i] if etiquetas else None)
    if etiquetas:
        ax.legend()
    return fig


def guardar_figura(fig, ruta, dpi=150):
    """Guarda la figura en disco (png, pdf, svg según la extensión)."""
    fig.savefig(ruta, dpi=dpi, bbox_inches="tight")
