# De un notebook a PyPI: cómo crece un proyecto

Ejemplo único: una señal con ruido y un suavizado por media móvil.

---

## Etapa 0: Notebook (JupyterHub del aula)

Una celda por bloque:

```python
import numpy as np
import matplotlib.pyplot as plt
```

```python
rng = np.random.default_rng(42)
t = np.linspace(0, 10, 200)
s = np.sin(t) + rng.normal(0, 0.3, 200)
```

```python
def suavizar(x, n=5):
    return np.convolve(x, np.ones(n) / n, mode="same")
```

```python
plt.plot(t, s)
plt.plot(t, suavizar(s))
plt.show()
```

**Dolor:** Kernel → Restart & Run All. ¿Qué pasa si ejecuto las celdas desordenadas?
**Paso siguiente:** las funciones se mudan a un `.py`.

---

## Etapa 1: Script único, sin entorno

`senal.py`

```python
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
```

```bash
python senal.py 0.5
```

**Dolor:** funciona porque numpy está instalado "por ahí". ¿Qué versión? ¿En la máquina de otro?

---

## Etapa 2: Entorno reproducible con uv

```bash
uv init senales
cd senales
uv add numpy matplotlib
cp ../senal.py main.py      # reemplaza el main.py generado
uv run main.py 0.5
```

Mirar: `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore`.

```bash
git add . && git commit -m "etapa 2: entorno" && git tag etapa-2
```

**Idea:** se versiona la receta, no la carpeta `.venv`.

---

## Etapa 3: Varios archivos

`datos.py`

```python
import numpy as np


def generar(n=200, ruido=0.3):
    rng = np.random.default_rng(42)
    t = np.linspace(0, 10, n)
    return t, np.sin(t) + rng.normal(0, ruido, n)
```

`filtros.py`

```python
import numpy as np


def suavizar(x, n=5):
    return np.convolve(x, np.ones(n) / n, mode="same")
```

`main.py`

```python
import sys
import matplotlib.pyplot as plt
from datos import generar
from filtros import suavizar

ruido = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
t, s = generar(ruido=ruido)
plt.plot(t, s)
plt.plot(t, suavizar(s))
plt.show()
```

```bash
uv run main.py 0.5
git add . && git commit -m "etapa 3: archivos" && git tag etapa-3
```

**Dolor:** `from datos import generar` funciona solo porque `main.py` está al lado de `datos.py` (Python agrega el directorio del script a `sys.path`). Desde un notebook, un test o cualquier otro proyecto: `ModuleNotFoundError`. No hay forma de *instalarlo* en el entorno.

```bash
uv run python -c "from filtros import suavizar"    # ModuleNotFoundError
```

---

## Etapa 4: Package

Proyecto nuevo con la estructura lista:

```bash
cd ..
uv init --package senales-willy      # cada alumno: su propio nombre
cd senales-willy
uv add numpy matplotlib
```

Resultado:

```
senales-willy/
├── pyproject.toml
├── README.md
└── src/
    └── senales_willy/
        └── __init__.py
```

Crear `src/senales_willy/datos.py` y `filtros.py` (mismo contenido que la etapa 3).

`src/senales_willy/__init__.py`

```python
from .datos import generar
from .filtros import suavizar

__version__ = "0.1.0"
```

`src/senales_willy/cli.py`

```python
import sys
import matplotlib.pyplot as plt
from . import generar, suavizar


def main():
    ruido = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    t, s = generar(ruido=ruido)
    plt.plot(t, s)
    plt.plot(t, suavizar(s))
    plt.show()
```

En `pyproject.toml`, la sección de scripts queda:

```toml
[project.scripts]
senales = "senales_willy.cli:main"
```

```bash
uv run senales 0.5
uv run python -c "import senales_willy; print(senales_willy.__version__)"
git add . && git commit -m "etapa 4: package" && git tag etapa-4
```

**Qué muestra:** `__init__.py` define la API pública; los imports relativos (`.`); el layout `src/`; ahora se puede importar desde cualquier lado.

---

## Etapa 5: Tests y calidad mínima

```bash
uv add --dev pytest ruff
mkdir tests
```

`tests/test_filtros.py`

```python
import numpy as np
from senales_willy import suavizar


def test_suavizar_constante():
    x = np.ones(20)
    assert np.allclose(suavizar(x)[5:-5], 1)
```

```bash
uv run pytest
uv run ruff check .
```

---

## Etapa 6: Publicar (primero en TestPyPI)

Completar `[project]` en `pyproject.toml`:

```toml
[project]
name = "senales-willy"
version = "0.1.0"
description = "Señal con ruido y suavizado"
readme = "README.md"
license = "MIT"
requires-python = ">=3.10"
dependencies = ["numpy", "matplotlib"]
```

Cuenta y token en <https://test.pypi.org> (hacerlo **antes** de la clase).

```bash
uv build
ls dist/                      # un .whl es un zip: unzip -l dist/*.whl
uv publish --publish-url https://test.pypi.org/legacy/ --token pypi-XXXX
```

Probar la instalación desde otro directorio:

```bash
cd /tmp
uv venv && source .venv/bin/activate
uv pip install --index https://test.pypi.org/simple/ \
    --index-strategy unsafe-best-match senales-willy
senales 0.5
```

(`unsafe-best-match` hace falta porque numpy y matplotlib se resuelven desde PyPI real, no desde TestPyPI.)

**Cierre:** cada alumno instala el paquete de un compañero.

**Para publicar en serio:** mismo `uv publish` sin `--publish-url`, con token de pypi.org. Un número de versión publicado no se puede reutilizar.