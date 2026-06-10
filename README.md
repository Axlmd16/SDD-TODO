# API de Tareas

API REST para gestionar tareas pendientes. Permite crear, listar, completar y eliminar tareas.

## Instalación

```bash
pip install -r requirements.txt
```

## Arranque

```bash
uvicorn main:app --reload
```

## URLs

- Documentación Swagger: http://localhost:8000/docs
- Documentación ReDoc: http://localhost:8000/redoc

## Endpoints

| Método | Endpoint              | Descripción              |
|--------|----------------------|--------------------------|
| POST   | `/tareas`            | Crear tarea              |
| GET    | `/tareas`            | Listar todas las tareas  |
| PATCH  | `/tareas/{id}/completar` | Marcar como completada |
| DELETE | `/tareas/{id}`       | Eliminar tarea           |
| GET    | `/health`            | Estado de la API         |

## Pruebas

```bash
pytest test_api.py -v
```