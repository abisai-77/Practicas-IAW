# Evidencias Práctica 2 — API de Órdenes (en memoria)

## Qué se implementó
- CRUD de órdenes en memoria (sin base de datos)
- `POST /orders`, `GET /orders`, `GET /orders/{id}`, `PUT /orders/{id}`, `DELETE /orders/{id}`
- Validación con Pydantic
- Pruebas con pytest

## Capturas a tomar
1. **pytest.png** — Resultado de `pytest -v` mostrando todos los tests pasando
2. **crear-orden.png** — Respuesta JSON de `POST /orders` con una orden nueva
3. **listar-ordenes.png** — Respuesta JSON de `GET /orders`
4. **orden-invalida.png** — Respuesta 422 al enviar datos inválidos

## Referencia
Las evidencias originales están en: `K:\Uni\IAW\practica2\evidencias\`
- pytest.jpg
- pytest.txt
- respuestas-paso4.md

## Cómo ejecutar
```
cd K:\Uni\IAW\practica2
python -m pytest tests/ -v
fastapi dev app/main.py
```
