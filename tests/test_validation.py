import os

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.routes_expenses import _check_expense
from app.routes_groups import _require_name


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("SPLITBILL_DB", os.path.join(tmp_path, "validation.db"))
    return TestClient(create_app())


def create_group(client):
    response = client.post(
        "/groups",
        json={"name": "Trip", "participants": ["Asha", "Dev"]},
    )
    return response.json()["id"]


@pytest.mark.parametrize(
    "amount",
    ["10.999", "NaN", "Infinity", "0.00", "-1.00", "Rs 10.00", 10.0, None],
)
def test_invalid_amounts_are_rejected(client, amount):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": "Asha", "amount": amount, "description": "cab"},
    )

    assert response.status_code == 400


def test_non_object_group_and_expense_payloads_are_rejected():
    with pytest.raises(ValueError):
        _require_name(None)
    with pytest.raises(ValueError):
        _check_expense(None, ["Asha"])


def test_group_with_no_participants_is_rejected(client):
    response = client.post("/groups", json={"name": "Trip", "participants": []})

    assert response.status_code == 400


def test_duplicate_group_participants_are_rejected(client):
    response = client.post(
        "/groups",
        json={"name": "Trip", "participants": ["Asha", "Asha"]},
    )

    assert response.status_code == 400


@pytest.mark.parametrize(
    "participants",
    [[], ["Nobody"], ["Asha", "Asha"], [None]],
)
def test_invalid_expense_participants_are_rejected(client, participants):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={
            "payer": "Asha",
            "amount": "10.00",
            "description": "cab",
            "participants": participants,
        },
    )

    assert response.status_code == 400


def test_invalid_expense_description_is_rejected(client):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": "Asha", "amount": "10.00", "description": 5},
    )

    assert response.status_code == 400


def test_missing_group_expense_returns_not_found(client):
    response = client.post(
        "/groups/999999/expenses",
        json={"payer": "Asha", "amount": "10.00", "description": "cab"},
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "path",
    ["/groups/999999", "/groups/999999/settlement", "/groups/999999/summary"],
)
def test_missing_group_returns_not_found(client, path):
    assert client.get(path).status_code == 404


def test_unknown_payer_is_rejected(client):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": "Nobody", "amount": "10.00", "description": "cab"},
    )

    assert response.status_code == 400


@pytest.mark.parametrize("payer", ["", None, 5])
def test_invalid_payer_values_are_rejected(client, payer):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": payer, "amount": "10.00", "description": "cab"},
    )

    assert response.status_code == 400


def test_expense_accepts_explicit_participants(client):
    group_id = create_group(client)
    response = client.post(
        f"/groups/{group_id}/expenses",
        json={
            "payer": "Asha",
            "amount": "10.00",
            "description": "cab",
            "participants": ["Dev"],
        },
    )

    assert response.status_code == 201
    assert response.json()["participants"] == ["Dev"]


@pytest.mark.parametrize(
    "payload",
    [
        {"name": "", "participants": ["Asha"]},
        {"name": "Trip", "participants": [""]},
    ],
)
def test_blank_group_names_and_participants_are_rejected(client, payload):
    assert client.post("/groups", json=payload).status_code == 400
