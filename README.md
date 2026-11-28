# Taller de Calidad — Semana 15

Ejercicio Kódigo: pruebas unitarias y documentación profesional.

## Ejecutar en VS Code (Windows)

1. Extraer el ZIP y abrir la carpeta `taller_calidad_semana15` con Archivo > Abrir carpeta.
2. Instalar la extensión Python de Microsoft si no está instalada.
3. Abrir una terminal PowerShell y ejecutar:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
```

4. Seleccionar `.venv` mediante `Python: Select Interpreter` para usar el panel Testing de VS Code.
5. Consultar el historial con `git log --oneline` y el estado con `git status`.

## Estructura

- `data/`: datos locales; los CSV se excluyen de Git.
- `src/procesamiento.py`: función documentada con estilo Google.
- `tests/test_procesamiento.py`: pruebas con datos conocidos, vacíos y errores.
- `.git/`: historial del repositorio incluido en la entrega.
- `.vscode/`: configuración de pytest para el editor.

## Contrato de la función

El enunciado no especifica columnas ni formato de retorno. Se adopta una columna numérica `venta` con el importe por registro y un diccionario con total, promedio y cantidad. Un DataFrame sin registros devuelve ceros; los importes inválidos generan errores explícitos.

```python
import pandas as pd
from src.procesamiento import calcular_metricas_ventas

print(calcular_metricas_ventas(pd.DataFrame({'venta': [100, 200, 300]})))
# {'total_ventas': 600.0, 'promedio_ventas': 200.0, 'cantidad_ventas': 3}
```

Las pruebas no requieren archivos CSV externos. El historial fue creado para esta solución con una identidad local genérica.
