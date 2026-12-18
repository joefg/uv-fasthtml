from datetime import datetime
from functools import lru_cache
from typing import Any, Callable

from .models import User

@lru_cache(32)
async def search_users(query: str) -> list[User]:
    users = await User.filter(gh_login__icontains(query))
    return users


async def get_user_by_id(id: int) -> User | None:
    return await User.get(id=id)


async def register_user(gh_user_info: dict) -> None:
    created_at = datetime.fromisoformat(gh_user_info["created_at"])
    new_user = await User.create(
        id=gh_user_info["id"],
        is_active=True,
        is_admin=False,
        gh_login=gh_user_info["login"],
        gh_node_id=gh_user_info["node_id"],
        gh_avatar_url=gh_user_info["avatar_url"],
        gh_type=gh_user_info["type"],
        gh_created_at=created_at,
    )
    return new_user


async def update_user(gh_user_info: dict) -> None:
    id = gh_user_info["id"]
    user = await User.get(id=id)
    user.is_active = True
    user.gh_login = gh_user_info["login"]
    user.gh_node_id = gh_user_info["node_id"]
    user.gh_avatar_url = gh_user_info["avatar_url"]
    user.gh_type = gh_user_info["type"]
    user.save()


async def delete_user(id: int) -> None:
    user = await User.get(id=id)
    await user.delete()


async def authenticate_user(id: int) -> bool:
    active_user = False
    user = await User.get(id=id)
    return user.is_active


async def update_last_login(id: int) -> None:
    user = await User.get(id=id)
    user.save()


async def set_user_admin(user_id: int, change_to: bool) -> None:
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).one()
    user.is_admin = change_to
    session.add(user)
    session.commit()


async def set_user_active(user_id: int, change_to: bool) -> None:
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).one()
    user.is_active = change_to
    session.add(user)
    session.commit()
