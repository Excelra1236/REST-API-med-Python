from fastapi import FastAPI
from endpoints.inside_temperature_endpoints import router

app = FastAPI()

app.include_router(router)