# Evidencias Práctica 5 — SQLAlchemy, Migraciones y Paginación

## Qué se implementó
- Base de datos SQLite con SQLAlchemy ORM
- Migraciones con Alembic
- Paginación con `limit` y `offset`
- Relaciones entre tablas (Orden → Comprobante)
- 21 tests en total

## Capturas a tomar
1. **pytest.png** — Resultado de `pytest -v` mostrando 21 passed
2. **migracion.png** — Terminal mostrando `alembic upgrade head` exitoso
3. **paginacion.png** — Respuesta de `GET /orders?limit=2&offset=0` y `?offset=2`
4. **persistencia.png** — Reiniciar el servidor y mostrar que los datos persisten

## Referencia
Las evidencias en `K:\Uni\IAW\practica5\evidencias\`:
- pytest.jpg / pytest.txt
- persistencia-tras-reinicio.jpg
- comprobacion-persistencia.md

## Cómo ejecutar
```
cd K:\Uni\IAW\practica5
alembic upgrade head
python -m pytest tests/ -v
fastapi dev app/main.py
```
