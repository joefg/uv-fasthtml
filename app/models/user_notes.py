from typing import Any, Callable

from .models import UserNote


async def get_user_notes(user_id: int) -> list[UserNote]:
    notes = await UserNote.filter(user_id=user_id).orderby('-created_at')
    return list(notes)


async def add_user_note(user_id: int, added_by_id: int, note: str) -> None:
    user_note = UserNote.create(user_id=user_id, note_added_by=added_by_id, note=note)
