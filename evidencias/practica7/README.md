# Evidencias Práctica 7 — Carrito y Comprobantes

## Capturas a tomar

1. **pytest-p7.png** — Resultado de `pytest tests/ -v` mostrando 31 passed
2. **carrito-agregar.png** — Pantalla del carrito con productos agregados (Teclado, Mouse) y total visible
3. **carrito-confirmar.png** — Pantalla de órdenes después de confirmar compra desde el carrito
4. **comprobante-subir.png** — Respuesta JSON al subir un PDF con `POST /orders/{id}/comprobantes`
5. **comprobante-listar.png** — Respuesta JSON de `GET /orders/{id}/comprobantes`
6. **comprobante-descargar.png** — Descarga del comprobante desde `GET /comprobantes/{id}/descarga`

## Cómo ejecutar

```
cd K:\Uni\IAW\practica5
python -m pytest tests/ -v
fastapi dev app/main.py
```
