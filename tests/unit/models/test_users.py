from app.models import users as users_model



async def test_get_user_by_id_found(sample_user):
    result = await users_model.get_user_by_id(12345)
    assert result is not None
    assert result.id == 12345
    assert result.gh_login == "testuser"


async def test_get_user_by_id_not_found(test_engine):
    result = await users_model.get_user_by_id(99999)
    assert result is None


async def test_register_user(sample_user_data):
    user_data = sample_user_data.copy()
    user_data["created_at"] = "2024-01-15T10:30:00Z"
    await users_model.register_user(user_data)
    result = await users_model.get_user_by_id(12345)
    assert result is not None
    assert result.gh_login == "testuser"
    assert result.is_active is True
    assert result.is_admin is False


async def test_search_users(sample_user):
    results = await users_model.search_users("test")
    assert len(results) == 1
    assert results[0].gh_login == "testuser"


def test_search_users_no_results(sample_user):
    results = users_model.search_users("nonexistent")
    assert len(results) == 0


def test_set_user_admin(sample_user):
    assert sample_user.is_admin is False
    users_model.set_user_admin(12345, True)
    result = users_model.get_user_by_id(12345)
    assert result.is_admin is True


def test_set_user_active(sample_user):
    assert sample_user.is_active is True
    users_model.set_user_active(12345, False)
    result = users_model.get_user_by_id(12345)
    assert result.is_active is False


def test_authenticate_user_active(sample_user):
    result = users_model.authenticate_user(12345)
    assert result is True


def test_authenticate_user_inactive(sample_user):
    users_model.set_user_active(12345, False)
    result = users_model.authenticate_user(12345)
    assert result is False


def test_update_user(sample_user):
    updated_info = {
        "id": 12345,
        "login": "updateduser",
        "node_id": "xyz789",
        "avatar_url": "https://example.com/new_avatar.png",
        "type": "User",
    }
    users_model.update_user(updated_info)
    result = users_model.get_user_by_id(12345)
    assert result.gh_login == "updateduser"
    assert result.gh_node_id == "xyz789"


def test_delete_user(sample_user):
    users_model.delete_user(12345)
    result = users_model.get_user_by_id(12345)
    assert result is None
