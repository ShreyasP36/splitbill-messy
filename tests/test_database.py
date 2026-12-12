import os

from fastapi.testclient import TestClient

from app.main import create_app


def test_apostrophes_are_stored_in_names_and_descriptions(tmp_path, monkeypatch):
    monkeypatch.setenv("SPLITBILL_DB", os.path.join(tmp_path, "apostrophe.db"))
    client = TestClient(create_app())
    name = "O'Brien's weekend"
    person = "O'Brien"
    description = "O'Brien's lunch"

    created = client.post(
        "/groups",
        json={"name": name, "participants": [person, "Asha"]},
    )
    assert created.status_code == 201
    group_id = created.json()["id"]

    expense = client.post(
        f"/groups/{group_id}/expenses",
        json={"payer": person, "amount": "10.00", "description": description},
    )

    assert expense.status_code == 201
    assert expense.json()["description"] == description
    assert client.get(f"/groups/{group_id}").json() == {
        "id": group_id,
        "name": name,
        "participants": [person, "Asha"],
    }
