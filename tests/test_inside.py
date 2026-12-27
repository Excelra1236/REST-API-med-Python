from datetime import datetime

from models.inside_temperature_measurement import InsideTemperatureMeasurement
from repositories.inside_temperature_repository import InsideTemperatureRepository
from services.inside_temperature_service import InsideTemperatureService


def test_valid_measurement():
    repository = InsideTemperatureRepository()
    service = InsideTemperatureService(repository)

    measurement = InsideTemperatureMeasurement(
        "inside-temp-01",
        "temperature",
        "inside",
        25.5,
        "°C",
        datetime.fromisoformat("2026-12-27T11:45:00+01:00")
    )

    assert service.register(measurement) is None
    assert service.get_latest() == measurement


def test_invalid_measurement():
    repository = InsideTemperatureRepository()
    service = InsideTemperatureService(repository)

    measurement = InsideTemperatureMeasurement(
        "inside-temp-01",
        "temperature",
        "inside",
        -5,
        "°C",
        datetime.fromisoformat("2026-12-27T11:45:00+01:00")
    )

    assert service.register(measurement) == "Temperature cannot be negative."
    assert service.get_latest() is None