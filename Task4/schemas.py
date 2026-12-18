import re
from pydantic import BaseModel, Field, field_validator, model_validator


class PaymentSummary(BaseModel):
    period: str = Field(..., description="Format YYYY-MM", examples=["2026-09"])
    country: str = Field(
        ..., min_length=2, max_length=2, description="ISO-2 Country code", examples=["IN"]
    )
    transaction_count: int = Field(..., ge=0)
    successful_transactions: int = Field(..., ge=0)
    success_rate: float = Field(..., ge=0.0, le=100.0)
    payment_volume: float = Field(..., ge=0.0)

    @field_validator("period")
    @classmethod
    def validate_period(cls, value: str) -> str:
        if not re.match(r"^\d{4}-(0[1-9]|1[0-2])$", value):
            raise ValueError("Period must follow format YYYY-MM")
        return value

    @model_validator(mode="after")
    def validate_counts_and_rate(self) -> "PaymentSummary":
        if self.successful_transactions > self.transaction_count:
            raise ValueError("successful_transactions cannot exceed transaction_count")
        return self