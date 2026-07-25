from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Proration Calculator")


class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: int
    days_in_actual_month: int
    spec: str


@app.get("/")
def home():
    return {
        "message": "Proration API is running"
    }


@app.post("/charge")
def calculate_proration(req: ProrationRequest):

    difference = req.new_price - req.old_price

    if req.spec == "v1":
        divisor = 30

    elif req.spec == "v2":
        divisor = req.days_in_actual_month

    else:
        raise HTTPException(
            status_code=400,
            detail="spec must be either 'v1' or 'v2'"
        )

    charge = difference * (req.days_remaining / divisor)

    return {
        "charge": charge
    }
