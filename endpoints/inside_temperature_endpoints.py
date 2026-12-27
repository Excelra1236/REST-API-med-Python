from fastapi import APIRouter, HTTPException

from models.inside_temperature_measurement import InsideTemperatureMeasurement
from repositories.inside_temperature_repository import InsideTemperatureRepository
from services.inside_temperature_service import InsideTemperatureService


router = APIRouter(prefix="/api/measurements/inside/temperature")

repository = InsideTemperatureRepository()
service = InsideTemperatureService(repository)


@router.post("", status_code=201)
def register(measurement: InsideTemperatureMeasurement):

    error = service.register(measurement)

    if error is not None:
        raise HTTPException(status_code=400, detail=error)

    return measurement


@router.get("/latest")
def get_latest():

    measurement = service.get_latest()

    if measurement is None:
        raise HTTPException(status_code=404, detail="No measurement found.")

    return measurement