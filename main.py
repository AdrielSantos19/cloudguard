"""Read a normalized AWS inventory supplied by the operator."""
from reglas import revisar
from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI(title="CloudGuard")


class Resource(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    name: str = Field(min_length=1, max_length=100)
    kind: Literal["bucket", "user"]
    public_block: bool | None = None
    versioning: bool | None = None
    console: bool | None = None
    mfa: bool | None = None


class Inventory(BaseModel):
    resources: list[Resource] = Field(min_length=1, max_length=500)


@app.post("/run")
def audit(data: Inventory):
    rows = []
    counts = {"pass": 0, "review": 0, "unknown": 0}
    for resource in data.resources:
        for row in revisar(resource):
            counts[row["state"]] += 1
            rows.append(row)
    return {"metrics": counts, "checks": rows}


@app.get("/")
def inicio():
    return FileResponse(Path(__file__).with_name("index.html"))
