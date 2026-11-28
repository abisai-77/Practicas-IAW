# Evidencias Práctica 4 — Servicio de Clientes y Formulario Web

## Qué se implementó
- Servicio externo de clientes con httpx
- Formulario web con Jinja2 (GET/POST `/web/ordenes/nueva`)
- Vista de lista de órdenes (`GET /web/ordenes`)
- Tests con cliente falso (sin dependencia de internet)

## Capturas a tomar
1. **pytest.png** — Resultado de `pytest -v` mostrando todos los tests pasando
2. **formulario-nueva-orden.png** — Pantalla del formulario en `/web/ordenes/nueva`
3. **formulario-error.png** — Formulario mostrando errores de validación
4. **lista-ordenes.png** — Pantalla de lista de órdenes en `/web/ordenes`

## Referencia
Las evidencias originales están en: `K:\Uni\IAW\practica4\evidencias\`
- formulario-error-validacion.jpg
- pytest.jpg
- pytest.txt
- respuestas-paso1.md

## Cómo ejecutar
```
cd K:\Uni\IAW\practica4
python -m pytest tests/ -v
fastapi dev app/main.py
```
