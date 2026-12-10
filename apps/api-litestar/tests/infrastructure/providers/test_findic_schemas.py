from decimal import Decimal

import pytest
from pydantic import ValidationError

from infrastructure.providers.schemas.indicator import (
    FindicIndicatorResponse,
)


def test_findic_indicator_response_validates_data():
    data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "codigo": "uf",
        "nombre": "Unidad de fomento (UF)",
        "unidad_medida": "Pesos",
        "serie": [
            {
                "fecha": "2026-12-10",
                "valor": 41509.95,
            }
        ],
    }

    result = FindicIndicatorResponse.model_validate(data)

    assert result.codigo == "uf"
    assert result.serie[0].valor == Decimal("41509.95")
    assert result.serie[0].fecha.isoformat() == "2026-12-10"


def test_findic_indicator_response_rejects_missing_fields():
    data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "codigo": "uf",
    }

    with pytest.raises(ValidationError):
        FindicIndicatorResponse.model_validate(data)


def test_findic_indicator_response_rejects_empty_series():
    data = {
        "version": "1.3.0",
        "autor": "findic.cl",
        "codigo": "uf",
        "nombre": "Unidad de fomento (UF)",
        "unidad_medida": "Pesos",
        "serie": [],
    }

    with pytest.raises(ValidationError):
        FindicIndicatorResponse.model_validate(data)