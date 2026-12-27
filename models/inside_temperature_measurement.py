from dataclasses import dataclass
from datetime import datetime


@dataclass
class InsideTemperatureMeasurement:
    deviceId: str
    type: str
    location: str
    value: float
    unit: str
    timestamp: datetime