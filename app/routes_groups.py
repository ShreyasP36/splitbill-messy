from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.db import get_group, insert_group
from app.exceptions import InvalidRequestError, NotFoundError, map_api_errors
from app.models import group_payload

router = APIRouter()


def _require_name(payload):
    if not isinstance(payload, dict):
        raise InvalidRequestError("body")
    name = payload.get("name")
    if not isinstance(name, str) or not name.strip():
        raise InvalidRequestError("name")
    people = payload.get("participants")
    if not isinstance(people, list) or len(people) == 0:
        raise InvalidRequestError("participants")
    cleaned = []
    for person in people:
        if not isinstance(person, str) or not person.strip():
            raise InvalidRequestError("participant")
        if person.strip() in cleaned:
            raise InvalidRequestError("duplicate")
        cleaned.append(person.strip())
    return name.strip(), cleaned


@router.post("/groups")
@map_api_errors
def post_group(payload: dict):
    name, participants = _require_name(payload)
    group_id = insert_group(name, participants)
    return JSONResponse(status_code=201, content=group_payload(group_id, name, participants))


@router.get("/groups/{group_id}")
@map_api_errors
def read_group(group_id: int):
    group = get_group(group_id)
    if group is None:
        raise NotFoundError("missing")
    return JSONResponse(content=group)
