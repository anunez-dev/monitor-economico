
from domain.indicators.enums import (
    DataProvider,
    ObservationFrequency,
)
from domain.indicators.models import IndicatorDefinition


INDICATORS: tuple[IndicatorDefinition, ...] = (
    IndicatorDefinition(
        code="uf",
        name="Unidad de fomento (UF)",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="uf",
    ),
    IndicatorDefinition(
        code="ivp",
        name="Índice de valor promedio (IVP)",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="ivp",
    ),
    IndicatorDefinition(
        code="dolar",
        name="Dólar observado",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="dolar",
    ),
    IndicatorDefinition(
        code="dolar_intercambio",
        name="Dólar acuerdo",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="dolar_intercambio",
        update_enabled=False,
    ),
    IndicatorDefinition(
        code="euro",
        name="Euro (pesos por euro)",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="euro",
    ),
    IndicatorDefinition(
        code="ipc",
        name="Índice de Precios al Consumidor (IPC)",
        unit="Porcentaje",
        frequency=ObservationFrequency.MONTHLY,
        provider=DataProvider.FINDIC,
        provider_code="ipc",
    ),
    IndicatorDefinition(
        code="utm",
        name="Unidad Tributaria Mensual (UTM)",
        unit="Pesos",
        frequency=ObservationFrequency.MONTHLY,
        provider=DataProvider.FINDIC,
        provider_code="utm",
    ),
    IndicatorDefinition(
        code="imacec",
        name="Imacec",
        unit="Porcentaje",
        frequency=ObservationFrequency.MONTHLY,
        provider=DataProvider.FINDIC,
        provider_code="imacec",
    ),
    IndicatorDefinition(
        code="tpm",
        name="Tasa Política Monetaria (TPM)",
        unit="Porcentaje",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="tpm",
    ),
    IndicatorDefinition(
        code="libra_cobre",
        name="Libra de Cobre",
        unit="Dólar",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="libra_cobre",
    ),
    IndicatorDefinition(
        code="tasa_desempleo",
        name="Tasa de desempleo mensual",
        unit="Porcentaje",
        frequency=ObservationFrequency.MONTHLY,
        provider=DataProvider.FINDIC,
        provider_code="tasa_desempleo",
    ),
    IndicatorDefinition(
        code="ipsa",
        name="IPSA (Índice de Precios Selectivo de Acciones)",
        unit="Puntos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="ipsa",
    ),
    IndicatorDefinition(
        code="yen",
        name="Yen (pesos por yen)",
        unit="Pesos",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="yen",
    ),
    IndicatorDefinition(
        code="bitcoin",
        name="Bitcoin",
        unit="Dólar",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="bitcoin",
    ),
    IndicatorDefinition(
        code="ethereum",
        name="Ethereum",
        unit="Dólar",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="ethereum",
    ),
    IndicatorDefinition(
        code="monero",
        name="Monero",
        unit="Dólar",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="monero",
    ),
    IndicatorDefinition(
        code="solana",
        name="Solana",
        unit="Dólar",
        frequency=ObservationFrequency.DAILY,
        provider=DataProvider.FINDIC,
        provider_code="solana",
    ),
)


def get_indicator(code: str) -> IndicatorDefinition:
    for indicator in INDICATORS:
        if indicator.code == code:
            return indicator

    raise ValueError(f"Indicador no encontrado: {code}")


def get_enabled_indicators() -> tuple[IndicatorDefinition, ...]:
    return tuple(
        indicator
        for indicator in INDICATORS
        if indicator.enabled
    )


def get_updatable_indicators() -> tuple[IndicatorDefinition, ...]:
    return tuple(
        indicator
        for indicator in INDICATORS
        if indicator.enabled and indicator.update_enabled
    )
