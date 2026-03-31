import re
from playwright.sync_api import Page, expect
import allure
import pytest


@allure.epic("ui_nominatim_test")
@allure.severity("blocker")
@allure.story("Проверка сайта на поисковик")
@allure.title("проверка на поиск")
@pytest.mark.parametrize('country', [
    ('New-Yourk'),
    ('Barbados'),
    ('Tuvalu'),
    ('Chile'),
    ('Afghanistan'),
    ('Honduras'),
    ('Test'),
    (' '),
    ('BARBADOS'),
    ('barbados'),
    ('bar#bados'),
    ('barbados1'),
    ('bar2bados'),
    ('A' * 100),
])
def ui_nominatim_test_search(page: Page, country) -> None:

    with allure.step("Открыть страницу поиска"):
        allure.attach(page.url, name="Initial URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(page.screenshot(), name="png", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Ввести поисковый запрос: '{country}'"):
        page.mouse.move(163, 100)
        page.mouse.click(163, 100)
        page.get_by_role("textbox", name="Search").clear()
        page.get_by_role("textbox", name="Search").fill(country)

    with allure.step("Нажать кнопку поиска"):
        page.mouse.move(576, 107)
        page.mouse.click(576, 107)

    with allure.step("Проверить поле поиска"):
        expect(page.get_by_role("textbox", name="Search")).to_be_visible()
        expect(page.get_by_role("textbox", name="Search")).to_have_value(country)

    with allure.step(f"Проверить URL после поиска для '{country}'"):
        current_url = page.url
        allure.attach(current_url, name="Current URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(page.screenshot(), name="png", attachment_type=allure.attachment_type.PNG)

    with allure.step(f"Проверить, что URL содержит параметр поиска для '{country}'"):
        assert "ui/search.html" in current_url, f"URL должен содержать 'ui/search.html'"
        assert f"q={country}" in current_url, f"URL должен содержать 'q={country}'"


@allure.epic("ui_nominatim_test")
@allure.severity("blocker")
@allure.story("Проверка сайта на revers")
@allure.title("проверка на reverse")
@pytest.mark.parametrize('lat, lon, zoom', [
    ('-9.911374', '-53.580959', '0'),
    ('82.689336', '-31.809395', '1'),
    ('-24.743005', '-32.115876', '2'),
    ('10.239005', '35.390495', '3'),
    ('-37.164761', '45.394554', '4'),
    ('82.689336', '-32.115876', '5'),
    ('-24.743005', '35.390495', '6'),
    ('10.239005', '45.394554', '7'),
    ('-37.164761', '-53.580959', '8'),
    ('-9.911374', '-31.809395', '9'),
    ('-24.743005', '45.394554', '10'),
    ('10.239005', '-53.580959', '11'),
    ('-37.164761', '-31.809395', '12'),
    ('-9.911374', '-32.115876', '13'),
    ('82.689336', '35.390495', '14'),
    ( '10.239005', '-31.809395', '15'),
    ('-37.164761', '-32.115876', '16'),
    ('-9.911374', '35.390495', '17'),
    ('82.689336', '45.394554', '18'),
])
def ui_nominatim_test_reverse(page: Page, lat, lon, zoom) -> None:
    with allure.step("Открыть страницу поиска"):
        page.get_by_role("link", name="Reverse").click()
        page.get_by_text("Advanced options").click()

    with allure.step(f"Ввести поисковый запрос: '{lat, lon, zoom}'"):
        page.get_by_role("textbox", name="lat").click()
        page.get_by_role("textbox", name="lat").clear()
        page.get_by_role("textbox", name="lat").fill(lat)
        page.get_by_role("textbox", name="lon").click()
        page.get_by_role("textbox", name="lon").clear()
        page.get_by_role("textbox", name="lon").fill(lon)
        page.get_by_label("max zoom").select_option(zoom)

    with allure.step("Нажать кнопку поиска"):
        page.get_by_role("button", name="Search").click()

    with allure.step(f"Проверить, что URL содержит параметр поиска для '{lat, lon, zoom}'"):
        current_url = page.url
        allure.attach(current_url, name="Current URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(page.screenshot(), name="png", attachment_type=allure.attachment_type.PNG)

        assert "ui/reverse.html" in current_url, f"URL должен содержать 'ui/reverse.html'"
        assert f"lat={lat}" in current_url, f"URL должен содержать 'lat={lat}'"
        assert f"lon={lon}" in current_url, f"URL должен содержать 'lon={lon}'"
        assert f"zoom={int(zoom)}" in current_url, f"URL должен содержать 'zoom={zoom}'"