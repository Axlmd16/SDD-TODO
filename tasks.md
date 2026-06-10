# tasks.md — Lista de Tareas de Implementación
**Nivel:** 3 — Tareas ejecutables  
**Metodología:** Spec-Driven Development (SDD)  
**Basado en:** `spec.md` + `plan.md`

> **¿Qué define este archivo?**  
> La lista ordenada y granular de lo que el agente debe hacer. Cada tarea es atómica, verificable y trazable a un requisito. El agente ejecuta tarea por tarea y marca cada una como completada.

---

## Estado de las tareas

- `[ ]` Pendiente  
- `[x]` Completada  

---

## Fase 1 — Infraestructura base

- [x] **T-01** Crear el archivo `requirements.txt` con las dependencias:
  ```
  fastapi>=0.111.0
  uvicorn[standard]>=0.29.0
  httpx>=0.27.0
  pytest>=8.0.0
  ```

- [x] **T-02** Crear `errors.py` con las clases de excepción del dominio:
  - `TareaNoEncontradaError` (para ID inexistente)
  - `TareaYaCompletadaError` (para tarea ya completada — RN-03)

- [x] **T-03** Crear `database.py` con:
  - Función `get_connection(db_path: str = "tareas.db")` que retorna una conexión SQLite con `row_factory = sqlite3.Row`
  - Función `init_db(db_path: str = "tareas.db")` que ejecuta `CREATE TABLE IF NOT EXISTS tareas (...)` según el esquema del `plan.md`

---

## Fase 2 — Schemas y modelos

- [x] **T-04** Crear `models.py` con los schemas Pydantic:
  - `TareaCreate`: `titulo` (str, obligatorio), `descripcion` (str, opcional, default `None`)
  - `TareaResponse`: `id`, `titulo`, `descripcion`, `completada` (bool), `creada_en` (str)
  - Ambos con `Field(description=..., examples=[...])` en cada campo
  - `TareaResponse` con `model_config = ConfigDict(from_attributes=True)`

---

## Fase 3 — Lógica de negocio

- [x] **T-05** Crear `repository.py` con la función `crear_tarea(titulo, descripcion, db_path)`:
  - Inserta la tarea con `completada=0` y `creada_en=datetime.now().isoformat()`
  - Retorna el registro creado como `dict`
  - Comentario de trazabilidad: `# RF-01 | RN-01`

- [x] **T-06** Agregar a `repository.py` la función `listar_tareas(db_path)`:
  - Retorna todas las filas de la tabla `tareas`
  - Comentario: `# RF-02`

- [x] **T-07** Agregar a `repository.py` la función `completar_tarea(tarea_id, db_path)`:
  - Si el ID no existe → lanzar `TareaNoEncontradaError`
  - Si ya está completada → lanzar `TareaYaCompletadaError` (RN-02, RN-03)
  - Si está pendiente → actualizar `completada=1`, retornar registro actualizado
  - Comentario: `# RF-03 | RN-02 | RN-03`

- [x] **T-08** Agregar a `repository.py` la función `eliminar_tarea(tarea_id, db_path)`:
  - Si el ID no existe → lanzar `TareaNoEncontradaError`
  - Ejecutar `DELETE`, retornar `True`
  - Comentario: `# RF-04`

---

## Fase 4 — Endpoints

- [x] **T-09** Crear `routers/__init__.py` (vacío)

- [x] **T-10** Crear `routers/tareas.py` con `APIRouter(prefix="/tareas", tags=["Tareas"])` y los 4 endpoints:
  - `POST /` → llama `crear_tarea`, responde 201. Captura ninguna excepción (solo Pydantic valida)
  - `GET /` → llama `listar_tareas`, responde 200 con lista de `TareaResponse`
  - `PATCH /{id}/completar` → llama `completar_tarea`, captura `TareaNoEncontradaError`→404 y `TareaYaCompletadaError`→422
  - `DELETE /{id}` → llama `eliminar_tarea`, captura `TareaNoEncontradaError`→404, responde 204

- [x] **T-11** Crear `main.py` con:
  - `FastAPI(title="API de Tareas", description="...", version="1.0.0")`
  - Patrón `lifespan` con `@asynccontextmanager` que llame `init_db()` al arrancar
  - `app.include_router(tareas_router)`
  - Endpoint `GET /health` → `{"status": "ok", "version": "1.0.0"}`

---

## Fase 5 — Pruebas

- [x] **T-12** Crear `test_api.py` con fixture `client` que use base de datos `:memory:` y `TestClient`:
  - `test_crear_tarea_exitosa` → POST → 201, `completada=false` (CA-01)
  - `test_crear_tarea_sin_titulo` → POST sin título → 422
  - `test_listar_tareas` → crear 2, GET → lista con 2 (CA-02)
  - `test_completar_tarea` → crear + completar → 200, `completada=true` (CA-03)
  - `test_completar_tarea_ya_completada` → completar dos veces → 422 (CA-05, RN-03)
  - `test_completar_tarea_inexistente` → id=9999 → 404
  - `test_eliminar_tarea` → crear + eliminar → 204, ya no aparece en lista (CA-04)
  - `test_eliminar_tarea_inexistente` → id=9999 → 404
  - `test_health` → GET /health → 200, `status=ok`

---

## Fase 6 — Documentación

- [x] **T-13** Crear `README.md` con:
  - Descripción del sistema
  - Instrucciones: `pip install -r requirements.txt`
  - Arranque: `uvicorn main:app --reload`
  - URLs: `http://localhost:8000/docs` y `http://localhost:8000/redoc`
  - Tabla de endpoints

---

## Criterio de éxito global

- [x] `uvicorn main:app --reload` arranca sin warnings
- [x] `http://localhost:8000/docs` muestra todos los endpoints documentados
- [x] `pytest test_api.py -v` → 9/9 tests pasados
- [x] Sin uso de `@app.on_event`, `orm_mode`, ni sintaxis deprecada
