from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()


class Currency(BaseModel):
    amount: float
    from_currency: str
    to_currency: str


@app.post("/convert")
def convert(data: Currency):

    url = f"https://open.er-api.com/v6/latest/{data.from_currency.upper()}"

    response = requests.get(url)

    if response.status_code != 200:
        return {"message": "Invalid Currency"}

    rates = response.json()["rates"]

    if data.to_currency.upper() not in rates:
        return {"message": "Target Currency Not Found"}

    rate = rates[data.to_currency.upper()]

    converted = data.amount * rate

    return {
        "from": data.from_currency.upper(),
        "to": data.to_currency.upper(),
        "amount": data.amount,
        "converted_amount": round(converted, 2)
    }