import pytest
from playwright.sync_api import Playwright, expect
from config import settings
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.personal_page import PersonalPage
import time

pytest_plugins = (
    'fixtures.pages',
    'fixtures.browsers',
    'fixtures.page_states'
)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)





@pytest.fixture(scope="session")
def storage_state(playwright: Playwright):

    browser = playwright.chromium.launch(headless=settings.headless)

    context = browser.new_context(base_url=settings.get_base_url())

    page = context.new_page()

    login_page = LoginPage(page=page)
    personal_page = PersonalPage(page=page)

    login_page.open()
    login_page.check_loaded()

    login_page.fill_login_form(login=settings.test_user.login, password=settings.test_user.password)

    personal_page.check_loaded()

    context.storage_state(path=str(settings.browser_state_file))

    context.close()
    browser.close()




"""    Была написала для Е2Е тестов, которые сейчас неактивны


@pytest.fixture
def clear_cart(cart_apage: CartPage):
    def empty_cart():
        cart_apage.open()
        cart_apage.check_loaded()

        while cart_apage.items.count() > 0:
            current_count = cart_apage.items.count()

            cart_apage.items.first.get_by_role(
                "button",
                name="Удалить"
            ).click()

            expect(cart_apage.items).to_have_count(
                current_count - 1,
                timeout=10000
            )

        expect(cart_apage.items).to_have_count(0)

    # Очистка перед тестом
    empty_cart()

    yield

    # Очистка после теста
    empty_cart()
"""


