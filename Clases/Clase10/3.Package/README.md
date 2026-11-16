# signals

Generación, filtrado, graficado y guardado de señales 1D.

```bash
uv run signals 0.5
```


## Chequeos

```bash
uv run python -c "import signals; help(signals)"
uv run python -c "import signals; print(signals.__version__, signals.__file__)"
uv run python -c "from signals import *; print(dir())"

```

## Python usage

### Instalación

```bash
uv add -e .
```

### Uso

```python
import signals

t, s = signals.seno()
s = signals.ruido(s, 0.3)
signals.graficar(t, s, signals.media_movil(s))
```
