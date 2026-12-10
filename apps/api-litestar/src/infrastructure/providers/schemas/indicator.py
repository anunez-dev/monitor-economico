
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class FindicObservation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    fecha: date
    valor: Decimal


class FindicIndicatorResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    version: str
    autor: str
    codigo: str
    nombre: str
    unidad_medida: str
    serie: list[FindicObservation] = Field(min_length=1)
