# Automatización y Análisis

Proyecto simple en Python para generar un reporte de producción ganadera.

## Descripción

El programa solicita el nombre de un animal y la producción en litros durante 3 días. Luego calcula el total, el promedio diario y clasifica la producción como:

- `Producción baja` si el promedio es menor a 8 litros
- `Producción adecuada` si el promedio es 8 litros o más

Finalmente, crea el archivo `reporte_produccion.txt` con los resultados.

## Archivos

- `main.py`: script principal que pide datos, calcula resultados y guarda el reporte.
- `reporte_produccion.txt`: archivo de salida que se genera automáticamente.
- `bitacora.md`: registro de actividades o notas del proyecto.
- `capturas/readme.txt`: notas o información adicional.

## Cómo usar

1. Abre una terminal en la carpeta del proyecto.
2. Ejecuta:

```bash
python main.py
```

3. Ingresa el nombre del animal y los litros de cada día.
4. Revisa el reporte generado en `reporte_produccion.txt`.

## Requisitos

- Python 3.x

## Notas

Puedes modificar los valores de comparación o el formato del reporte dentro de `main.py` según tus necesidades.
