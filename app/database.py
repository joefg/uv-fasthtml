from contextlib import asynccontextmanager
from tortoise.contrib.starlette import RegisterTortoise

import config

@asynccontextmanager
async def db_lifespan(app):
    async with RegisterTortoise(
        app=app,
        config=config.TORTOISE_ORM,
        generate_schemas=False
    ):
        yield
