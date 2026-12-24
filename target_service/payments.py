"""Fake payments service that the orders service calls during checkout."""
from __future__ import annotations

import asyncio

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="payments")


class Payment(BaseModel):
    # Lets the orders fault switch make this service slow, for local testing only.
    delay_seconds: float = Field(default=0, ge=0, le=30)


@app.post("/pay")
async def pay(payment: Payment):
    await asyncio.sleep(payment.delay_seconds)
    return {"status": "paid"}
