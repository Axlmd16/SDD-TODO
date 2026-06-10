from datetime import datetime
from typing import Any, Dict, List, Optional

from database import get_connection
from errors import TareaNoEncontradaError, TareaYaCompletadaError


def crear_tarea(titulo: str, descripcion: Optional[str], db_path: str) -> Dict[str, Any]:
    # RF-01 | RN-01
    created_at = datetime.now().isoformat()
    conn = get_connection(db_path)
    cursor = conn.execute(
        "INSERT INTO tareas (titulo, descripcion, completada, creada_en) VALUES (?, ?, 0, ?)",
        (titulo, descripcion, created_at)
    )
    conn.commit()
    tarea_id = cursor.lastrowid
    conn.close()

    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()
    conn.close()

    return dict(row)


def listar_tareas(db_path: str) -> List[Dict[str, Any]]:
    # RF-02
    conn = get_connection(db_path)
    rows = conn.execute("SELECT * FROM tareas").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def completar_tarea(tarea_id: int, db_path: str) -> Dict[str, Any]:
    # RF-03 | RN-02 | RN-03
    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()

    if row is None:
        conn.close()
        raise TareaNoEncontradaError(f"La tarea con ID {tarea_id} no existe")

    if row["completada"] == 1:
        conn.close()
        raise TareaYaCompletadaError(f"La tarea {tarea_id} ya está completada")

    conn.execute("UPDATE tareas SET completada = 1 WHERE id = ?", (tarea_id,))
    conn.commit()
    conn.close()

    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()
    conn.close()

    return dict(row)


def eliminar_tarea(tarea_id: int, db_path: str) -> bool:
    # RF-04
    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM tareas WHERE id = ?", (tarea_id,)).fetchone()

    if row is None:
        conn.close()
        raise TareaNoEncontradaError(f"La tarea con ID {tarea_id} no existe")

    conn.execute("DELETE FROM tareas WHERE id = ?", (tarea_id,))
    conn.commit()
    conn.close()
    return True