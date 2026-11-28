# Evidencias Práctica 8 — Cliente SOAP Almacén

## Capturas a tomar

1. **pytest-p8.png** — Resultado de `pytest tests/ -v` mostrando 46 passed
2. **almacen-corriendo.png** — Terminal con `fastapi dev almacen_soap/main.py --port 8001` iniciado
3. **endpoint-existencia.png** — Respuesta JSON de `GET /productos/Teclado/existencia` en el navegador o Swagger
4. **endpoint-404.png** — Respuesta 404 de `GET /productos/ProductoInventado/existencia`
5. **endpoint-carrito-almacen.png** — Carrito mostrando error cuando se intenta agregar cantidad mayor al stock

## Cómo ejecutar

```
# Terminal 1 — almacén SOAP
cd K:\Uni\IAW\practica5
fastapi dev almacen_soap/main.py --port 8001

# Terminal 2 — API principal
cd K:\Uni\IAW\practica5
fastapi dev app/main.py

# Terminal 3 — tests
cd K:\Uni\IAW\practica5
python -m pytest tests/ -v
```
