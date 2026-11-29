import pytest
from _pytest.fixtures import SubRequest
from playwright.sync_api import Playwright
from config import settings
from tools.playwright.playwright_page import initialize_playwright_page
from pages.login_page import LoginPage
from pages.personal_page import PersonalPage

@pytest.fixture(params=settings.browsers)
def page(request: SubRequest, playwright: Playwright):

    yield from initialize_playwright_page(
        playwright=playwright,
        test_name=request.node.name,
        browser_type=request.param,
        request=request
    )



@pytest.fixture(params=settings.browsers)
def authorized_page(request: SubRequest, playwright: Playwright, storage_state):

    yield from initialize_playwright_page(
        playwright=playwright,
        test_name=request.node.name,
        browser_type=request.param,
        request=request,
        storage_state=settings.browser_state_file
    )









