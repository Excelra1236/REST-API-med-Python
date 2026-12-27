from models.inside_temperature_measurement import InsideTemperatureMeasurement


class InsideTemperatureRepository:

    def __init__(self):
        self._measurements = []

    def add(self, measurement: InsideTemperatureMeasurement):
        self._measurements.append(measurement)

    def get_latest(self):
        if not self._measurements:
            return None

        return self._measurements[-1]