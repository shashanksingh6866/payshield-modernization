import pytest
from pydantic import ValidationError
from schemas import PaymentSummary


def test_valid_payment_summary():
    data = {
        "period": "2026-09",
        "country": "IN",
        "transaction_count": 120000,
        "successful_transactions": 112000,
        "success_rate": 93.33,
        "payment_volume": 458000000.0,
    }
    obj = PaymentSummary(**data)
    assert obj.country == "IN"
    assert obj.success_rate == 93.33


def test_invalid_period_format():
    data = {
        "period": "2026-13",  # Invalid month 13
        "country": "IN",
        "transaction_count": 100,
        "successful_transactions": 90,
        "success_rate": 90.0,
        "payment_volume": 1000.0,
    }
    with pytest.raises(ValidationError):
        PaymentSummary(**data)


def test_successful_exceeds_total():
    data = {
        "period": "2026-09",
        "country": "IN",
        "transaction_count": 100,
        "successful_transactions": 150,  # Cannot exceed total
        "success_rate": 150.0,
        "payment_volume": 1000.0,
    }
    with pytest.raises(ValidationError):
        PaymentSummary(**data)