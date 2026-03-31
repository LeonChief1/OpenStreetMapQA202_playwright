import pytest
import os
import glob
import allure
import shutil
from datetime import datetime
from playwright.sync_api import Page, expect




@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Настройка контекста браузера"""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Настройка запуска браузера - ВИДИМЫЙ РЕЖИМ"""
    return {
        **browser_type_launch_args,
        "headless": False,
    }


# Новая фикстура для контекста с видео
@pytest.fixture(scope="function")
def context(browser):
    """Создает контекст с записью видео"""
    video_dir = "videos"
    if not os.path.exists(video_dir):
        os.makedirs(video_dir)

    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        record_video_dir=video_dir,  # Директория для видео
        record_video_size={"width": 1920, "height": 1080}
    )

    yield context

    context.close()


@pytest.fixture(scope="function")
def page(context):
    """Создает страницу с видео и открывает нужный URL"""
    page = context.new_page()
    page.goto("https://nominatim.openstreetmap.org/ui/search.html")
    yield page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для сохранения результата теста"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        item.rep_call = report


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_teardown(item, nextitem):
    """Прикрепляет видео в Allure при падении теста"""
    yield

    if hasattr(item, 'rep_call') and item.rep_call.failed:

        try:
            video_paths = getattr(item, '_video_paths', [])

            for i, video_path in enumerate(video_paths):
                if video_path and os.path.exists(video_path):
                    allure.attach.file(
                        video_path,
                        name=f"Видео упавшего теста - {item.name} - {i + 1}",
                        attachment_type=allure.attachment_type.WEBM,
                    )
                else:
                    print(f"Видео файл не найден: {video_path}")

            if not video_paths:
                video_dir = "videos"
                if os.path.exists(video_dir):
                    video_files = glob.glob(os.path.join(video_dir, "*.webm"))
                    if video_files:
                        latest_video = max(video_files, key=os.path.getctime)
                        allure.attach.file(
                            latest_video,
                            name=f"Видео упавшего теста - {item.name}",
                            attachment_type=allure.attachment_type.WEBM,
                        )
                        # print(f"Видео найдено и прикреплено: {latest_video}")
                    else:
                        print("Видео файлы не найдены в папке videos")

        except Exception as e:
            print(f"Ошибка при прикреплении видео: {e}")


@pytest.fixture(scope="session", autouse=True)
def cleanup_after_tests():
    """Очищает папку с видео после завершения всех тестов"""
    yield

    video_dir = "videos"
    if os.path.exists(video_dir):
        shutil.rmtree(video_dir)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("page", None)
        if page:
            try:
                current_url = page.url
                screenshot = page.screenshot(full_page=True)

                allure.attach(
                    current_url,
                    name=f"Current URL - {item.name}",
                    attachment_type=allure.attachment_type.TEXT,
                )

                allure.attach(
                    screenshot,
                    name=f"Screenshot - {item.name}",
                    attachment_type=allure.attachment_type.PNG,
                )

            except Exception as e:
                print(f"Не удалось прикрепить URL/скриншот: {e}")