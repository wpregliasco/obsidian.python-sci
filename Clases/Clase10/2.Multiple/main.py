import sys
import matplotlib.pyplot as plt
from datos import generar
from filtros import suavizar

ruido = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
t, s = generar(ruido=ruido)
plt.plot(t, s)
plt.plot(t, suavizar(s))
plt.show()


'''
- Funciona con:
    $ uv run main.py 0.5

- Esos imports solo andan desde esta carpeta. 
- from datos import generar 
  funciona solo porque main.py está al lado de datos.py 
  (Python agrega el directorio del script a sys.path). 
  Desde un notebook, un test o cualquier otro proyecto: 
  ModuleNotFoundError. No hay forma de instalarlo 
  en el entorno.
- No tiene documentación de uso.
'''