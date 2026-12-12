import os

from fastapi.testclient import TestClient

from app.main import create_app


def test_summary_and_settlement_use_persisted_expenses_and_configured_currency(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("SPLITBILL_DB", os.path.join(tmp_path, "summary.db"))
    monkeypatch.setenv("SPLITBILL_CURRENCY", "INR")
    monkeypatch.setenv("CURRENCY", "stale")
    client = TestClient(create_app())
    group = client.post(
        "/groups",
        json={"name": "Trip", "participants": ["Asha", "Dev"]},
    ).json()
    group_id = group["id"]

    assert client.get(f"/groups/{group_id}/settlement").json() == {"transfers": []}
    assert client.get(f"/groups/{group_id}/summary").json() == {
        "summary": "Trip is settled"
    }

    expense = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": "Asha", "amount": "10.00", "description": "cab"},
    )
    assert expense.status_code == 201
    assert expense.json()["participants"] == ["Asha", "Dev"]

    assert client.get(f"/groups/{group_id}/settlement").json() == {
        "transfers": [{"from": "Dev", "to": "Asha", "amount": "5.00"}]
    }
    assert client.get(f"/groups/{group_id}/summary").json() == {
        "summary": "Trip | Dev pays Asha INR 5.00"
    }
