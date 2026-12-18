from fastapi import FastAPI, HTTPException, Header, Query
from schemas import PaymentSummary

app = FastAPI(title="PayShield Analytics API")

MOCK_DB = {
    ("2026-09", "IN"): {
        "period": "2026-09",
        "country": "IN",
        "transaction_count": 120000,
        "successful_transactions": 112000,
        "success_rate": 93.33,
        "payment_volume": 458000000.00,
    }
}


@app.get("/analytics/payment-summary", response_model=PaymentSummary)
def get_payment_summary(
    period: str = Query(..., pattern=r"^\d{4}-(0[1-9]|1[0-2])$"),
    country: str = Query(..., min_length=2, max_length=2),
    authorization: str | None = Header(default="Bearer valid_token"),
):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401, detail="Missing or invalid Bearer token"
        )

    key = (period, country)
    if key in MOCK_DB:
        return MOCK_DB[key]
    else:
        return {
            "period": period,
            "country": country,
            "transaction_count": 0,
            "successful_transactions": 0,
            "success_rate": 0.0,
            "payment_volume": 0.0,
        }