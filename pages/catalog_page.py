import re

import allure
from playwright.sync_api import Page, expect

from components.catalog.card_catalog_component import CardCatalogComponent
from components.catalog.filter_catalog.catalog_filter_component import CatalogSelectedFilterComponent
from components.filter.filter_component import FilterComponent
from components.headers.catalog_header_component import CatalogHeaderComponent
from components.headers.header_component import HeaderComponent
from elements.button import Button
from elements.text import Text
from pages.product_list_page import ProductListPage
from tools.enums.category import Category
from tools.enums.routes import Rout
from tools.enums.sort_type import SortType
from tools.function import check_equal


class CatalogPage(ProductListPage):

    ROUTE = Rout.CATALOG
    URL_PATTERN = re.compile(r"luara-art\.ru/catalog(?!/product)(/.*?)?(\?.*)?$")

    def __init__(self, page: Page):
        super().__init__(page)

        self.header = HeaderComponent(page)
        self.catalog_header = CatalogHeaderComponent(page)
        self.filter = FilterComponent(page)

        self.title_category = Text(page.locator('div.h1_b_cat h1'), 'Заголовок Категории')
        self.catalog_selected_filter = CatalogSelectedFilterComponent(page)

        self.reset_all_filter_button = Button(page.get_by_role('link', name='Сбросить всё'), 'Сбросить всё')


    @allure.step('Переход назад на Главную страницу')
    def back_to_main_page(self):
        self.go_back()

    def check_loaded_with_category(self, category_name: Category):
        self.check_current_url()
        self.check_opened_category(category_name)



    @allure.step('Проверка загрузки Страницы Каталога')
    def check_loaded_without_filter(self):
        self.check_current_url()
        self.check_elements_without_filter()

    @allure.step('Проверка элементов Страницы Каталога')
    def check_elements(self):
        self.catalog_header.check_title_catalog_filter()
        self.filter.check_elements()





    @allure.step("Сортировка каталога по значению")
    def sort_products_by_value(self, sort_type: SortType):
        self.catalog_header.select_sort(sort_type)

        self.catalog_header.check_selected_sort(sort_type)



    @allure.step('Проверка элементов Каталога Без фильтрации')
    def check_elements_without_filter(self):
        self.catalog_header.check_without_filter()
        self.check_cards_visible()


    @allure.step('Проверка элементов Каталога, отфильтрованного по Категории')
    def check_elements_filter_products(self):
        self.catalog_header.check_title_catalog_filter()
        self.title_category.check_visible()

        self.catalog_selected_filter.check_visible()
        self.check_cards_visible()


    #

    @allure.step('Проверка, что категория "{category_name}" выбрана в каталоге')
    def check_selected_filter(self, category_name: Category):
        self.catalog_selected_filter.check_elements(category_name)
        self.title_category.check_have_text(category_name)
        self.catalog_header.check_filter_by_category(category_name)


    @allure.step('Проверка, что все товары относятся к категории "{category_name}"')
    def check_products_category(self, category_name: Category):
        count_cards = self.cards.count()

        assert count_cards > 0, 'В каталоге нет карточек товаров — проверка категории невозможна'

        for i in range(count_cards):
            card = CardCatalogComponent(self.page, self.cards.nth(i))

            card.check_name_have_category(category_name.lower())


    @allure.step('Проверить открытие каталога с выбранной категорией "{category_name}"')
    def check_opened_category(self, category_name: Category):
        self.check_selected_filter(category_name)
        self.check_products_category(category_name.text_name)



    @allure.step("Получение Списка цен товаров")
    def get_products_prices(self) -> list[int]:
        prices = []

        for i in range(self.cards.count()):
            card = CardCatalogComponent(self.page,self.cards.nth(i))
            prices.append(card.get_price())

        return prices

    @allure.step("Получение Списка названий товаров")
    def get_products_names(self) -> list[str]:
        names = []

        for i in range(self.cards.count()):
            card = CardCatalogComponent(self.page,self.cards.nth(i))
            names.append(card.get_name())

        return names

    @allure.step('Проверка, что названия товаров содержат {value}')
    def check_names_contain_text(self, value: str):
        names = self.get_products_names()
        assert len(names) > 0, 'В каталоге нет карточек товаров — проверка названий невозможна'

        for name in names:
            assert value.lower() in name.lower(), f'Название товара {name} не содержит {value}'


    @allure.step("Проверка сортировки по возрастанию цены")
    def check_prices_sorted_asc(self):
        prices = self.get_products_prices()
        assert len(prices) > 0, 'В каталоге нет карточек товаров — проверка сортировки невозможна'

        assert prices == sorted(prices), f'Цены отсортированы неверно'


    @allure.step("Проверка сортировки по убыванию цены")
    def check_prices_sorted_desc(self):
        prices = self.get_products_prices()
        assert len(prices) > 0, 'В каталоге нет карточек товаров — проверка сортировки невозможна'

        assert prices == sorted(prices, reverse=True), f'Цены отсортированы неверно'


    @allure.step('Проверка, что заголовок каталога содержит {expected}')
    def check_title(self, expected: str):
        self.title_category.check_contain_text(expected)

    @allure.step('Проверка диапазона цен товара')
    def check_range_prices(self, min_price: int , max_price: int):
        prices = self.get_products_prices()

        for price in prices:
            assert min_price <= int(price) <= max_price,  f'Цена товара {price} не входит в диапазон от {min_price} до {max_price}'



    @allure.step('Проверка URL фильтра цены от {min_price} до {max_price}')
    def check_price_filter_url(self, min_price: int, max_price: int):
        pattern = re.compile(rf".*from-{min_price}-to-{max_price}/apply.*")
        self.check_current_url_expected(pattern)

    @allure.step('Проверка количества карточек товаров: {expected_count}')
    def check_cards_count(self, expected_count: int) -> None:
        expect(self.cards).to_have_count(expected_count)


    @allure.step('Сбросить фильтры')
    def reset_filter_from_block_filter(self):
        self.filter.click_reset()

    @allure.step('Сброс всех фильтров')
    def reset_all_filter(self):
        self.click_reset_all()

    @allure.step('Нажатие кнопки "Сбросить все"')
    def click_reset_all(self):
        self.reset_all_filter_button.click()


    @allure.step('Проверка, что фильтры не выбраны')
    def check_filters_reset(self):
        self.filter.price.check_min_price("")
        self.filter.price.check_max_price("")

        self.filter.check_metall_not_selected()
        self.filter.check_category_not_selected()

        self.reset_all_filter_button.check_not_visible()


