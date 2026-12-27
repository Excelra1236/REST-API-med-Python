import math

from models.inside_temperature_measurement import InsideTemperatureMeasurement
from repositories.inside_temperature_repository import InsideTemperatureRepository


class InsideTemperatureService:

    def __init__(self, repository: InsideTemperatureRepository):
        self._repository = repository

    def register(self, measurement: InsideTemperatureMeasurement):

        if not measurement.deviceId.strip():
            return "Sensor id is missing."

        if measurement.type != "temperature":
            return "Invalid measurement type."

        if measurement.location != "inside":
            return "Invalid location."

        if measurement.unit != "°C":
            return "Invalid temperature unit."

        if measurement.value is None:
            return "Temperature value is missing."

        if not math.isfinite(measurement.value):
            return "Invalid temperature value."

        if measurement.value < 0:
            return "Temperature cannot be negative."

        if measurement.timestamp is None:
            return "Timestamp is missing."

        if measurement.timestamp.utcoffset() is None:
            return "Timestamp must include timezone information."

        self._repository.add(measurement)

        return None

    def get_latest(self):
        return self._repository.get_latest()