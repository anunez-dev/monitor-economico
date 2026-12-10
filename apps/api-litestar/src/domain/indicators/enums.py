
from enum import StrEnum


class DataProvider(StrEnum):
    FINDIC = "findic"


class ObservationFrequency(StrEnum):
    DAILY = "daily"
    MONTHLY = "monthly"
    IRREGULAR = "irregular"

class IngestionRunType(StrEnum):
    INITIAL_IMPORT = "initial_import"
    DAILY_UPDATE = "daily_update"
    RECONCILIATION = "reconciliation"
    MANUAL = "manual"


class IngestionRunStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"