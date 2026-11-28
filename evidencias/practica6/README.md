# Evidencias Práctica 6 — Subida y Descarga de Comprobantes

## Qué se implementó
- `POST /orders/{id}/comprobantes` — subir archivo (PDF, PNG, JPEG)
- `GET /orders/{id}/comprobantes` — listar comprobantes de una orden
- `GET /comprobantes/{id}/descarga` — descargar archivo
- Validación por firma de archivo (magic bytes), no por extensión
- Límite de 2 MB por archivo
- 26 tests en total (21 + 5 de comprobantes)

## Capturas a tomar
1. **pytest.png** — Resultado de `pytest -v` mostrando 26 passed
2. **subir-pdf.png** — Respuesta JSON de `POST /orders/1/comprobantes` con un PDF
3. **listar-comprobantes.png** — Respuesta JSON de `GET /orders/1/comprobantes`
4. **descargar.png** — Archivo descargado con `GET /comprobantes/1/descarga`
5. **tipo-incorrecto.png** — Respuesta 415 al subir un archivo que no es PDF/PNG/JPEG
6. **tamaño-excedido.png** — Respuesta 413 al subir un archivo mayor a 2 MB

## Cómo ejecutar
```
cd K:\Uni\IAW\practica5
python -m pytest tests/ -v
fastapi dev app/main.py
```
