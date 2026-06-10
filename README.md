# API de Tareas

API REST para gestionar tareas pendientes. Permite crear, listar, completar y eliminar tareas.

## Enfoque de Desarrollo

Este proyecto fue desarrollado utilizando el enfoque **Spec-Driven Development (SDD)**, donde la implementación se genera a partir de especificaciones previamente definidas.

### Flujo SDD

```text
Idea
 ↓
SPEC.md
 ↓
PLAN.md
 ↓
TASKS.md
 ↓
Implementación con IA
 ↓
Código
```

### Artefactos SDD

| Archivo     | Descripción                                                                     |
| ----------- | ------------------------------------------------------------------------------- |
| `SPEC.md`   | Define los requisitos funcionales, reglas de negocio y criterios de aceptación. |
| `PLAN.md`   | Describe la arquitectura, modelo de datos y decisiones técnicas.                |
| `TASKS.md`  | Contiene las tareas de implementación organizadas de forma secuencial.          |
| `AGENTS.md` | Instrucciones y contexto para el agente de IA encargado de la implementación.   |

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

| Método | Endpoint                 | Descripción                      |
| ------ | ------------------------ | -------------------------------- |
| POST   | `/tareas`                | Crear tarea                      |
| GET    | `/tareas`                | Listar todas las tareas          |
| PATCH  | `/tareas/{id}/completar` | Marcar una tarea como completada |
| DELETE | `/tareas/{id}`           | Eliminar tarea                   |
| GET    | `/health`                | Estado de la API                 |

## Pruebas

```bash
pytest test_api.py -v
```

## Tecnologías

- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Pytest

## Documentación Generada

La documentación interactiva de la API se genera automáticamente mediante OpenAPI y está disponible en:

- Swagger UI: `/docs`
- ReDoc: `/redoc`
