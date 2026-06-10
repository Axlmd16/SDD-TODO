import sqlite3


def get_connection(db_path: str = "tareas.db"):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str = "tareas.db"):
    conn = get_connection(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tareas (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo      TEXT    NOT NULL,
            descripcion TEXT,
            completada  INTEGER NOT NULL DEFAULT 0,
            creada_en   TEXT    NOT NULL
        );
        """
    )
    conn.commit()
    conn.close()