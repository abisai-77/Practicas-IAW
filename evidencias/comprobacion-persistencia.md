# Práctica 5 · Comprobación de persistencia

Pasos realizados (con el servidor `fastapi dev app/main.py`):

1. Al arrancar el servidor se crea el archivo **`ordenes.db`** (SQLite).
2. Se creó una orden desde `/web/ordenes/nueva` (Leanne Graham · Teclado mecánico · cantidad 2 · precio 350) → total 700.00, estado pendiente.
3. Se **detuvo** el servidor (Ctrl+C) y se **volvió a levantar**.
4. Al abrir `/web/ordenes` la orden **sigue ahí**, porque está guardada en la base de datos y no en memoria.

Respuesta de la API tras reiniciar (`GET /orders`):

```json
[{"cliente":"Leanne Graham","producto":"Teclado mecánico","cantidad":2,"precio_unitario":350.0,"id":1,"total":700.0,"status":"pendiente","creada":"2026-10-31T01:27:31.373290"}]
```

## Evidencias
- `pytest.jpg` — salida de `pytest -v` con las **14 pruebas** en verde (las 4 de la práctica 2 pasan sin cambios).
- `persistencia-tras-reinicio.jpg` — la lista `/web/ordenes` mostrando la orden después de reiniciar el servidor.

> Nota: `ordenes.db` no se sube al repositorio (está en `.gitignore`).
