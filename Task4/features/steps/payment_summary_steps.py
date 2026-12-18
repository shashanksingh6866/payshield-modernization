from behave import given, then, when
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


@given("the API is running")
def step_given_api_running(context):
    context.client = client


@when(
    'the client requests GET "{url}" with token "{token}"'
)
def step_when_get_with_token(context, url, token):
    headers = {"Authorization": token}
    context.response = context.client.get(url, headers=headers)


@when('the client requests GET "{url}" without auth token')
def step_when_get_without_token(context, url):
    context.response = context.client.get(url)


@then("the API response status code should be {status_code:d}")
def step_then_status_code(context, status_code):
    assert (
        context.response.status_code == status_code
    ), f"Expected {status_code}, got {context.response.status_code}"


@then("the response payload success_rate should be between {low:f} and {high:f}")
def step_then_check_rate_range(context, low, high):
    data = context.response.json()
    rate = data["success_rate"]
    assert (
        low <= rate <= high
    ), f"success_rate {rate} is outside range [{low}, {high}]"


@then("transaction_count should be {count:d}")
def step_then_check_tx_count(context, count):
    data = context.response.json()
    assert (
        data["transaction_count"] == count
    ), f"Expected count {count}, got {data['transaction_count']}"