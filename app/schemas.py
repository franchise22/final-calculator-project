from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, FiniteFloat


class CalculationRequest(BaseModel):
    operand1: FiniteFloat
    operand2: FiniteFloat

    operation: Literal[
        "add",
        "subtract",
        "multiply",
        "divide",
        "power",
        "modulus"
    ]


class CalculationResponse(CalculationRequest):
    id: int
    result: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)