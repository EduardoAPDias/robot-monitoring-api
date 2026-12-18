from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

import queries

# 1. Inicialização da API
app = FastAPI()


# 2. Modelo de cadastro
class Robot(BaseModel):
    id: int = Field(gt=0)
    battery: int = Field(ge=0, le=100)
    status: Literal["online", "offline"]


# 3. Modelo de atualização
class RobotUpdate(BaseModel):
    battery: int | None = Field(default=None, ge=0, le=100)
    status: Literal["online", "offline"] | None = None


# 4. Geração de relatório
def generate_report(robots):
    if not robots:
        return {
            "online_count": 0,
            "average_battery": None,
            "low_battery": [],
            "highest_battery": None,
        }

    online_count = 0
    total_battery = 0
    low_battery = []
    highest_battery = robots[0]["battery"]

    for robot in robots:

        if robot["status"] == "online":
            online_count += 1

        total_battery += robot["battery"]

        if robot["battery"] < 20:
            low_battery.append(robot["id"])

        if robot["battery"] > highest_battery:
            highest_battery = robot["battery"]

    average_battery = total_battery / len(robots)

    return {
        "online_count": online_count,
        "average_battery": average_battery,
        "low_battery": low_battery,
        "highest_battery": highest_battery,
    }


# 5. Página inicial
@app.get("/")
def home():
    return {"message": "Robot Monitoring API"}


# 6. Consultar todos os robôs (ALTERADO)
@app.get("/robots")
def get_robots():
    return queries.get_robots()
