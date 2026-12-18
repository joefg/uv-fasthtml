from models.models import User

async def get_db_info():
    ret = await User.raw("select * from tortoise_migrations;")
    return ret
