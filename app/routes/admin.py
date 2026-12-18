from fasthtml.common import APIRouter, HTTPException

from auth.utils import require_admin, from_same_origin
import config
from components.page import page_content as page

import models.users as users_model
import models.user_notes as user_notes_model

from pages.admin import (
    admin_page, user_page, user_card, users_table, notes_list
)

admin_app = APIRouter("/admin")

@admin_app.get("/")
@from_same_origin
@require_admin
async def get_admin(request, session):
    return await page(config.APP_NAME, admin_page(), session=session)


@admin_app.post("/users")
@from_same_origin
@require_admin
async def search(request, session, query: str):
    results = await users_model.search_users(query)
    if not results: return "No user found"
    if len(query) >= 5: return users_table(results)
    else: return users_table(None)


@admin_app.get("/user/{id}")
@from_same_origin
@require_admin
async def get_user(request, session, id: int):
    user = await users_model.get_user_by_id(id)
    notes = await user_notes_model.get_user_notes(id)
    if not user: raise HTTPException(status_code=404)
    hide_operations = session["user_id"] == id
    return await page(config.APP_NAME, user_page(user, notes, hide_operations), session=session)


@admin_app.get("/user/{id}/notes")
@from_same_origin
@require_admin
async def get_user_notes(request, session, id: int):
    notes = await user_notes_model.get_user_notes(id)
    if not notes: raise HTTPException(status_code=404)
    return notes_list(notes)


@admin_app.post("/user/{id}/add-note")
@from_same_origin
@require_admin
async def add_note(request, session, id: int, note: str):
    existing_notes = await user_notes_model.get_user_notes(id)
    if note == "": return notes_list(existing_notes)
    await user_notes_model.add_user_note(id, session["user_id"], note)
    updated_notes = await user_notes_model.get_user_notes(id)
    return notes_list(updated_notes)


@admin_app.post("/user/{id}/grant-admin")
@from_same_origin
@require_admin
async def grant_admin(request, session, id: int):
    user = await users_model.get_user_by_id(id)
    if not user: raise HTTPException(status_code=404)
    if bool(user.is_admin): raise HTTPException(status_code=409)
    if session["user_id"] == id: raise HTTPException(status_code=400)
    else:
        await users_model.set_user_admin(user.id, True)
        user = await users_model.get_user_by_id(user.id)
        updated_notes = await user_notes_model.get_user_notes(id)
    return user_card(user, updated_notes)


@admin_app.post("/user/{id}/revoke-admin")
@from_same_origin
@require_admin
async def revoke_admin(request, session, id: int):
    user = await users_model.get_user_by_id(id)
    if not user: raise HTTPException(status_code=404)
    if not bool(user.is_admin): raise HTTPException(status_code=409)
    if session["user_id"] == id: raise HTTPException(status_code=400)
    else:
        await users_model.set_user_admin(user.id, False)
        user = await users_model.get_user_by_id(user.id)
        updated_notes = await user_notes_model.get_user_notes(id)
    return user_card(user, updated_notes)


@admin_app.post("/user/{id}/activate")
@from_same_origin
@require_admin
async def activate_user(request, session, id: int):
    user = await users_model.get_user_by_id(id)
    if not user: raise HTTPException(status_code=404)
    if bool(user.is_active): raise HTTPException(status_code=409)
    if session["user_id"] == id: raise HTTPException(status_code=400)
    else:
        await users_model.set_user_active(user.id, True)
        user = await users_model.get_user_by_id(user.id)
        updated_notes = await user_notes_model.get_user_notes(id)
    return user_card(user, updated_notes)


@admin_app.post("/user/{id}/deactivate")
@from_same_origin
@require_admin
async def deactivate_user(request, session, id: int):
    user = await users_model.get_user_by_id(id)
    if not user: raise HTTPException(status_code=404)
    if not bool(user.is_active): raise HTTPException(status_code=409)
    if session["user_id"] == id: raise HTTPException(status_code=400)
    else:
        await users_model.set_user_active(user.id, False)
        user = await users_model.get_user_by_id(user.id)
        updated_notes = await user_notes_model.get_user_notes(id)
    return user_card(user, updated_notes)
