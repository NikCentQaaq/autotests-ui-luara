import allure
from playwright.sync_api import Page, expect
from components.base_component import BaseComponent
from components.headers.middle_header_component import MiddleHeaderComponent
from components.headers.top_header_component import TopHeaderComponent
from components.headers.top_panel_component import TopPanelComponent
from tools.function import check_equal


class HeaderComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.top_header = TopHeaderComponent(page)
        self.middle_header = MiddleHeaderComponent(page)
        self.top_panel = TopPanelComponent(page)


    @allure.step('Проверка компонентов Header')
    def check_elements(self, authorized: bool = False):
        self.top_header.check_elements()
        self.middle_header.check_elements(authorized)
        self.top_panel.check_elements()

    @allure.step('Проверка видимости Шапки Сайта')
    def visible_check(self):
        self.top_header.container.check_visible()
        self.middle_header.container.check_visible()
        self.top_panel.img_panel.check_visible()




    @allure.step("Открытие корзины")
    def open_cart_page(self):
        self.middle_header.click_cart()

    @allure.step('Получение количества товаров в корзине')
    def get_num_cart(self) -> int:
        count = self.middle_header.num_cart.get_text()
        return int(count) if count else 0


    @allure.step('Проверка количества товаров в корзине')
    def check_quantity(self, expected: int):
        expect(self.middle_header.num_cart.get_locator()
        ).to_have_text(str(expected))




    @allure.step('Поиск товара "{value}"')
    def search(self, value: str):
        self.middle_header.input_search(value)
        self.middle_header.click_all_search_button()

    @allure.step('Поиск без результатов "{value}"')
    def search_with_no_results(self, value: str):
        self.middle_header.input_search(value)
        self.middle_header.click_search_button()

    @allure.step("Открытие главной страницы")
    def open_main_page(self):
        self.middle_header.click_logo()

    @allure.step("Открытие страницы Авторизации")
    def open_login_page(self):
        self.middle_header.click_login()

    @allure.step("Открытие страницы Акций")
    def open_aktsii_page(self):
        self.top_header.click_promo()

    @allure.step("Открытие страницы Магазинов")
    def open_magazines_page(self):
        self.top_header.click_shops()


    @allure.step('Проверка отображения кнопки "Войти"')
    def check_login_visible(self):
        self.middle_header.login.check_visible()

    @allure.step('Проверка отображения кнопки личного кабинета')
    def check_personal_visible(self):
        self.middle_header.personal.check_visible()






