from pathlib import Path
from typing import Generator

import allure
from playwright.sync_api import Playwright, Page
from pytest_playwright.pytest_playwright import browser_type

from config import settings, Browser




def initialize_playwright_page(
        playwright: Playwright,
        browser_type: Browser,
        test_name: str,
        request,
        storage_state: str | None = None
) -> Generator[Page, None, None]:
    """
    Создает и настраивает объект Page Playwright для выполнения теста.

    Выполняет:
    - запуск указанного браузера;
    - создание нового BrowserContext;
    - настройку базового URL, записи видео, trace и storage state;
    - создание новой страницы.

    После завершения теста:
    - сохраняет trace и видео;
    - прикладывает их к Allure только при падении теста;
    - удаляет артефакты успешных тестов;
    - закрывает браузер.
    """

    browser = playwright[browser_type].launch(
        headless=settings.headless
    )

    context = browser.new_context(
        base_url=settings.get_base_url(),
        storage_state=storage_state,
        record_video_dir=settings.videos_dir
    )

    page = context.new_page()

    trace_path = settings.tracing_dir.joinpath(f'{test_name}.zip')
    video = page.video

    try:
        context.tracing.start(
            screenshots=True,
            snapshots=True,
            sources=True
        )

        yield page

    finally:
        try:
            if browser.is_connected():
                context.tracing.stop(path=trace_path)
        finally:
            try:
                context.close()
            finally:
                if browser.is_connected():
                    browser.close()

        rep_call = getattr(request.node, "rep_call", None)

        if rep_call is not None and rep_call.failed:
            if trace_path.exists():
                allure.attach.file(
                    trace_path,
                    name="trace",
                    extension="zip"
                )

            if video is not None:
                video_path = Path(video.path())

                if video_path.exists():
                    allure.attach.file(
                        video_path,
                        name="video",
                        attachment_type=allure.attachment_type.WEBM
                    )
        else:
            trace_path.unlink(missing_ok=True)

            if video is not None:
                video_path = Path(video.path())
                video_path.unlink(missing_ok=True)



