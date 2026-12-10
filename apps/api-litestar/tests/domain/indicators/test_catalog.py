
import pytest

from domain.indicators.catalog import (
    INDICATORS,
    get_enabled_indicators,
    get_indicator,
    get_updatable_indicators,
)


def test_catalog_contains_17_indicators():
    assert len(INDICATORS) == 17


def test_get_indicator_returns_uf():
    indicator = get_indicator("uf")

    assert indicator.code == "uf"
    assert indicator.name == "Unidad de fomento (UF)"


def test_get_indicator_raises_for_unknown_code():
    with pytest.raises(ValueError, match="Indicador no encontrado"):
        get_indicator("indicador_inexistente")


def test_get_enabled_indicators_returns_17_indicators():
    assert len(get_enabled_indicators()) == 17


def test_get_updatable_indicators_excludes_dolar_intercambio():
    indicators = get_updatable_indicators()
    codes = {indicator.code for indicator in indicators}

    assert len(indicators) == 16
    assert "dolar_intercambio" not in codes


def test_dolar_intercambio_remains_enabled():
    indicator = get_indicator("dolar_intercambio")

    assert indicator.enabled is True
    assert indicator.update_enabled is False
