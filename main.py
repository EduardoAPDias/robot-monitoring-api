from http.client import HTTPException
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI()

class Robot(BaseModel):
    id: int = Field(gt=0)
    battery: int = Field(ge=0, le=100)
    status: Literal["online", "offline"]

class RobotUpdate(BaseModel):
    battery: int | None = Field(default=None,  ge=0, le=100)
    status: Literal["online", "offline"] | None = None

robots = [
    {"id": 1, "battery": 85, "status": "online"},
    {"id": 2, "battery": 15, "status": "online"},
    {"id": 3, "battery": 60, "status": "offline"},
    {"id": 4, "battery": 10, "status": "online"},
    {"id": 5, "battery": 95, "status": "online"}
]

from http.client import HTTPException
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI()

class Robot(BaseModel):
    id: int = Field(gt=0)
    battery: int = Field(ge=0, le=100)
    status: Literal["online", "offline"]

class RobotUpdate(BaseModel):
    battery: int | None = Field(default=None,  ge=0, le=100)
    status: Literal["online", "offline"] | None = None

robots = [
    {"id": 1, "battery": 85, "status": "online"},
    {"id": 2, "battery": 15, "status": "online"},
    {"id": 3, "battery": 60, "status": "offline"},
    {"id": 4, "battery": 10, "status": "online"},
    {"id": 5, "battery": 95, "status": "online"}
]

def generate_report(robots):
    online_count = 0
    total_battery = 0
    low_battery = []
    highest_battery = robots[0]["battery"]

    for robot in robots:
        if robot["id"] == 3:
            robot["status"] = "online"
            robot["battery"] = 100

        if robot["status"] == "online":
            online_count += 1

        total_battery += robot["battery"]

        if robot["battery"] <= 20:
            low_battery.append(robot["id"])

        if robot["battery"] > highest_battery:
            highest_battery = robot["battery"]

    average_battery = total_battery / len(robots)

    return {
        "online_count": online_count,
        "average_battery": average_battery,
        "low_battery": low_battery,
        "highest_battery": highest_battery
    }

@app.get("/")
def home():
    return {"message": "Robot Monitoring API"}

@app.get("/robots")
def get_robots():
    return [
        robots
    ]

@app.get("/reports")
def get_reports():
    return [
        generate_report(robots)
    ]
@app.get("/robots/{robot_id}")
def get_robot(robot_id: int):
    for robot in robots:
        if robot["id"] == robot_id:
            return robot

    raise HTTPException(
        status_code=404,
        detail="Robot not found"
    )

@app.post("/robots", status_code=201)
def create_robot(robot: Robot):
    for existing_robot in robots:
        if existing_robot["id"] == robot.id:
            raise HTTPException(
                status_code=409,
                detail="Robot ID already exists"

            )
    robots.append(robot.model_dump())
    return robot

@app.patch("/robots/{robot_id}")
def update_robot(robot_id: int, robot_update: RobotUpdate):
    for robot in robots:
        if robot["id"] == robot_id:
            updates = robot_update.model_dump(exclude_none=True)
            robot.update(updates)
            return robot

    raise HTTPException(
        status_code=404,
        detail="Robot not found"
    )

@app.get("/")
def home():
    return {"message": "Robot Monitoring API"}

@app.get("/robots")
def get_robots():
    return [
        robots
    ]

@app.get("/reports")
def get_reports():
    return [
        generate_report(robots)
    ]
@app.get("/robots/{robot_id}")
def get_robot(robot_id: int):
    for robot in robots:
        if robot["id"] == robot_id:
            return robot

    raise HTTPException(
        status_code=404,
        detail="Robot not found"
    )


@app.post("/robots", status_code=201)
def create_robot(robot: Robot):
    for existing_robot in robots:
        if existing_robot["id"] == robot.id:
            raise HTTPException(
                status_code=409,
                detail="Robot ID already exists"

            )
    robots.append(robot.model_dump())
    return robot

@app.patch("/robots/{robot_id}")
def update_robot(robot_id: int, robot_update: RobotUpdate):
    for robot in robots:
        if robot["id"] == robot_id:
            updates = robot_update.model_dump(exclude_none=True)
            robot.update(updates)
            return robot

    raise HTTPException(
        status_code=404,
        detail="Robot not found"
    )

@app.delete("/robots/{robot_id}")
def delete_robot(robot_id: int):
    for robot in robots:
        if robot["id"] == robot_id:
            robots.remove(robot)
            return {"message": "Robot deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Robot not found"
    )