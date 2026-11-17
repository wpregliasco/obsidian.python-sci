---
tags:
  - Project
users:
  - "[[jazminluminari]]"
  - "[[Carlos Daniel Luzi]]"
  - "[[Caro-88]]"
link: https://github.com/cd-luzi/CursoPythonIB_proy_termo
---
Link: https://github.com/cd-luzi/CursoPythonIB_proy_termo
## Integrantes
- [[jazminluminari]]
- [[Carlos Daniel Luzi]]
- [[Caro-88]]

## Discusión de nombres

### serios
- `comparacion-termodinamica-agua-nist`
- `propiedades-agua-nist-vs-thermochem`

### Nerdies

- `steam-table-showdown`
- `h2o-delta-nist`

### Divertidos

- `nist-picking`
- `delta-h2o-force`

### Pésimos

- `proyecto-final`
- `Agua Termo Test (2).py`
- `cosas-del-nist-v3-FINAL-ahora-si`

---
## Biblioteca recomendada

Playwright: https://playwright.dev/

Hay tres capas de scrapping:
- a mano: request + beautifulsoup (+ consola)
- browser record (playwright)

---

Ejemplo: https://www.wunderground.com/dashboard/pws/IBARIL75/table/2026-11-16/2026-11-16/daily

- Los datos diarios no se pueden bajar, pero los muestra en una tabla
- la tabla tiene un locator:
  ```python
  locator("pws-history-table div").filter(has_text="Time Temperature Dew Point")
  ```

- Programa
> [!Tip]- Programa de codegen
> ```python
> import re
> import csv
> from playwright.sync_api import Playwright, sync_playwright, expect
> 
> def run(playwright: Playwright) -> None:
>     browser = playwright.chromium.launch(headless=False)
>     context = browser.new_context()
>     page = context.new_page()
>     page.goto("https://www.wunderground.com/dashboard/pws/IBARIL75/table/2026-11-16/2026-11-16/daily")
>      table = locator("pws-history-table div").filter(has_text="Time Temperature Dew Point")
> 	 save(table)
>     # ---------------------
>     context.close()
>     browser.close()
>
> def save(table):
>  filas = [] 
>  for tr in tabla.locator("tr").all(): 
> 	 celdas = tr.locator("th, td").all_inner_texts() 
> 	 filas.append([c.strip() for c in celdas]) 
> 	 with open("tabla.csv", "w", newline="", encoding="utf-8-sig") as f: csv.writer(f).writerows(filas)
> 
> with sync_playwright() as playwright:
>     run(playwright)
>  ```

> [!Tip]- Prompt
>   usando playwright y uv, necesito bajar de la página de Weather Underground la tabla con los datos meteorológicos de Rancho Grande, Bariloche y salvarla como csv en el file tablita.csv
>   