
import re
from random import randrange

import allure
from playwright.sync_api import Page, expect

from components.base_component import BaseComponent
from elements.text import Text


class SizeProductComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.container = page.locator("div.sizing-box")
        self.size = self.container.locator("div.sizing-check")
        self.active_size = self.container.locator(".sizing-check.active")

        self.split = Text(
            page.get_by_test_id("split-payment-amount"),
            "Яндекс Сплит"
        )

    @allure.step("Получение выбранного размера")
    def get_selected_size(self) -> str:
        if self.active_size.count() == 0:
            return ""

        expect(self.active_size).to_be_visible()
        return self.active_size.inner_text().strip()

    @allure.step("Выбор случайного размера из доступных")
    def select_random_size(self):
        # Ожидаем загрузку элемента Яндекс Сплит,
        # который может влиять на выбор размера.
        if self.split.get_locator().is_visible(timeout=1000):
            self.split.check_visible()

        expect(self.size.first).to_be_visible()

        count = self.size.count()
        size = self.size.nth(randrange(count))

        self.select_size(size)

    @allure.step("Выбор размера при необходимости")
    def select_size_if_needed(self):
        count = self.size.count()

        # Размеров нет — выбор не требуется.
        if count == 0:
            return

        # Единственный размер должен выбираться автоматически.
        if count == 1:
            expect(self.active_size).to_have_count(1)
            return

        # Если размер уже выбран, повторно не выбираем.
        if self.active_size.count() == 1:
            return

        # Если размер не выбран — выбираем случайный.
        self.select_random_size()

    @allure.step("Выбор размера")
    def select_size(self, size):
        expect(size).to_be_visible()

        print("\nДО КЛИКА:")
        print(size.evaluate("(el) => el.outerHTML"))

        size.click(force=True)
        self.page.wait_for_timeout(1000)

        print("\nПОСЛЕ КЛИКА:")
        print(size.evaluate("(el) => el.outerHTML"))

        print("\nВСЕ ДОСТУПНЫЕ РАЗМЕРЫ:")
        print(
            self.size.evaluate_all(
                "(els) => els.map(el => el.outerHTML)"
            )
        )
