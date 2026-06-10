# plan.md — Plan Técnico: API de Tareas
**Nivel:** 2 — Solución técnica  
**Metodología:** Spec-Driven Development (SDD)  
**Basado en:** `spec.md`

> **¿Qué define este archivo?**  
> El *cómo*. Traduce los requisitos de negocio a decisiones técnicas concretas: arquitectura, stack, estructura y diseño de la API.

---

## Stack tecnológico

| Capa         | Tecnología                          |
|--------------|-------------------------------------|
| Framework    | FastAPI (Python 3.11+)              |
| Persistencia | SQLite con `sqlite3` (stdlib)       |
| Validación   | Pydantic v2                         |
| Servidor     | Uvicorn                             |
| Pruebas      | pytest + httpx (TestClient)         |

---

## Estructura de carpetas

```
todo-api/
├── main.py          ← App FastAPI con lifespan
├── database.py      ← Conexión SQLite, init_db()
├── models.py        ← Schemas Pydantic
├── repository.py    ← Lógica de negocio + acceso a datos
├── errors.py        ← Excepciones del dominio
├── routers/
│   ├── __init__.py
│   └── tareas.py    ← Endpoints /tareas
├── test_api.py      ← Pruebas automatizadas
├── requirements.txt
└── README.md
```

---

## Modelo de datos

### Tabla `tareas`
```sql
CREATE TABLE IF NOT EXISTS tareas (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo      TEXT    NOT NULL,
    descripcion TEXT,
    completada  INTEGER NOT NULL DEFAULT 0,  -- 0=pendiente, 1=completada
    creada_en   TEXT    NOT NULL             -- ISO 8601
);
```

---

## Diseño de la API REST

| Método | Endpoint             | Descripción              | RF     |
|--------|----------------------|--------------------------|--------|
| POST   | `/tareas`            | Crear tarea              | RF-01  |
| GET    | `/tareas`            | Listar todas las tareas  | RF-02  |
| PATCH  | `/tareas/{id}/completar` | Marcar como completada | RF-03 |
| DELETE | `/tareas/{id}`       | Eliminar tarea           | RF-04  |
| GET    | `/health`            | Estado de la API         | —      |

---

## Schemas Pydantic

```
TareaCreate       → body de POST /tareas  (titulo obligatorio, descripcion opcional)
TareaResponse     → respuesta de todos los endpoints  
```

---

## Manejo de errores

| Excepción               | Condición                        | HTTP |
|-------------------------|----------------------------------|------|
| `TareaNoEncontradaError`| ID no existe                     | 404  |
| `TareaYaCompletadaError`| Completar tarea ya completada    | 422  |

Los routers capturan las excepciones del dominio. El repository nunca lanza `HTTPException`.

---

## Restricciones de implementación

- Usar `lifespan` (no `@app.on_event`) — es el patrón actual de FastAPI
- Pydantic v2: usar `ConfigDict(from_attributes=True)`, no `orm_mode`
- Cada endpoint documentado con `summary`, `description`, `response_model` y `responses`
- Cada función en `repository.py` con comentario de trazabilidad al RF o RN correspondiente
