from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TareaCreate(BaseModel):
    titulo: str = Field(
        description="Título de la tarea",
        examples=["Comprar leche"]
    )
    descripcion: Optional[str] = Field(
        default=None,
        description="Descripción detallada de la tarea",
        examples=["Comprar leche descremada en el supermercado"]
    )


class TareaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(
        description="ID único de la tarea",
        examples=[1]
    )
    titulo: str = Field(
        description="Título de la tarea",
        examples=["Comprar leche"]
    )
    descripcion: Optional[str] = Field(
        default=None,
        description="Descripción detallada de la tarea",
        examples=["Comprar leche descremada en el supermercado"]
    )
    completada: bool = Field(
        description="Indica si la tarea está completada",
        examples=[False]
    )
    creada_en: str = Field(
        description="Fecha de creación en formato ISO 8601",
        examples=["2024-01-15T10:30:00"]
    )