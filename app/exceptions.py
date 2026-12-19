from fasthtml.common import A, H2, P
from fasthtml.pico import Container
from starlette.background import BackgroundTasks

from alert import telegram as tg_alert
import config
from components.page import page_content as page


async def _error_page(session, header, text):
    error = Container(H2(header), P(text), A("Go home", href="/"))
    return await page(config.APP_NAME, error, session=session)


async def forbidden(request, exception):
    return await _error_page(
        request.session,
        "403: Forbidden",
        "Permissions insufficient to access resource.",
    )


async def internal_error(request, exception):
    tasks = BackgroundTasks()
    import traceback
    msg = (
        f"Something went wrong on {config.APP_NAME}!\n" +
        "\n```" +
        "\n".join(traceback.format_exception(exception)) +
        "```"
    )
    tasks.add_task(tg_alert, msg=msg)
    return await _error_page(
        request.session, "500: Internal Error", "Oops, something went wrong."
    ), tasks


async def not_found(request, exception):
    return await _error_page(
        request.session,
        "404: Page Not Found",
        f"Sorry, the page '{request.url.path}' doesn't exist.",
    )


async def unauthorised(request, exception):
    return await _error_page(
        request.session,
        "401: Unauthorised",
        "Sorry, you are not allowed to access this resource.",
    )


handlers = {401: unauthorised, 403: forbidden, 404: not_found, 500: internal_error}
