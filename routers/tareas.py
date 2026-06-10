from fastapi import APIRouter, HTTPException, status
from fastapi.responses import JSONResponse

import repository
from errors import TareaNoEncontradaError, TareaYaCompletadaError
from models import TareaCreate, TareaResponse

tareas_router = APIRouter(prefix="/tareas", tags=["Tareas"])

DB_PATH = "tareas.db"


@tareas_router.post(
    "/",
    response_model=TareaResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear tarea",
    description="Crea una nueva tarea con título y descripción opcional",
    responses={
        201: {"description": "Tarea creada exitosamente"},
    },
)
def crear_tarea(tarea: TareaCreate):
    result = repository.crear_tarea(
        titulo=tarea.titulo,
        descripcion=tarea.descripcion,
        db_path=DB_PATH,
    )
    result["completada"] = bool(result["completada"])
    return result


@tareas_router.get(
    "/",
    response_model=list[TareaResponse],
    summary="Listar tareas",
    description="Lista todas las tareas existentes",
    responses={
        200: {"description": "Lista de tareas"},
    },
)
def listar_tareas():
    results = repository.listar_tareas(db_path=DB_PATH)
    for r in results:
        r["completada"] = bool(r["completada"])
    return results


@tareas_router.patch(
    "/{id}/completar",
    response_model=TareaResponse,
    summary="Completar tarea",
    description="Marca una tarea como completada",
    responses={
        200: {"description": "Tarea completada exitosamente"},
        404: {"description": "Tarea no encontrada"},
        422: {"description": "La tarea ya está completada"},
    },
)
def completar_tarea(id: int):
    try:
        result = repository.completar_tarea(tarea_id=id, db_path=DB_PATH)
        result["completada"] = bool(result["completada"])
        return result
    except TareaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except TareaYaCompletadaError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(e))


@tareas_router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar tarea",
    description="Elimina una tarea por su ID",
    responses={
        204: {"description": "Tarea eliminada exitosamente"},
        404: {"description": "Tarea no encontrada"},
    },
)
def eliminar_tarea(id: int):
    try:
        repository.eliminar_tarea(tarea_id=id, db_path=DB_PATH)
        return JSONResponse(content=None, status_code=status.HTTP_204_NO_CONTENT)
    except TareaNoEncontradaError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))