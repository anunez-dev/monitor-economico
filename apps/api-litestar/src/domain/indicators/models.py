
from pydantic import BaseModel, ConfigDict

from domain.indicators.enums import (
    DataProvider,
    ObservationFrequency,
)


class IndicatorDefinition(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
    )

    code: str
    name: str
    unit: str
    frequency: ObservationFrequency
    provider: DataProvider
    provider_code: str
    enabled: bool = True
    update_enabled: bool = True
