
import time

from config import settings
from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.main_page import MainPage
from pages.product_page import ProductPage
from tools.enums.category import Category


class TestE2E:

    def test_eee(
            self,
            main_apage: MainPage,
            catalog_apage: CatalogPage,
            product_apage: ProductPage,
            cart_apage: CartPage,
            clear_cart
    ):

        main_apage.open()
        main_apage.check_loaded()
        time.sleep(1)

        # Первый товар — кольца
        main_apage.open_category(Category.EARRINGS)
        catalog_apage.check_loaded_with_category(Category.EARRINGS)
        time.sleep(1)

        catalog_apage.open_product_card_by_index(index=2)
        product_apage.check_loaded()
        time.sleep(1)

        product1 = product_apage.add_product_to_cart()
        product_apage.header.check_quantity_cart(1)
        time.sleep(1)

        # Возвращаемся в каталог
        product_apage.back_to_catalog_page()
        catalog_apage.check_loaded_with_category(Category.EARRINGS)
        time.sleep(1)

        catalog_apage.back_to_main_page()
        main_apage.check_loaded()
        time.sleep(1)

        # Второй товар — браслеты
        main_apage.open_category(Category.BRACELETS)
        catalog_apage.check_loaded_with_category(Category.BRACELETS)
        time.sleep(1)

        catalog_apage.open_product_card_by_index(index=5)
        product_apage.check_loaded()
        time.sleep(1)

        product2 = product_apage.add_product_to_cart()
        time.sleep(5)
        product_apage.header.check_quantity_cart(2)


        # Проверяем корзину
        product_apage.header.open_cart_page()
        time.sleep(3)
        cart_apage.check_loaded()
        cart_apage.check_cart_with_products()



        expected_products = [product1, product2]
        cart_apage.check_products(expected_products)

        # Проверяем сохранность корзины в новом контексте
        browser = product_apage.page.context.browser

        context = browser.new_context(
            base_url=settings.get_base_url(),
            storage_state=product_apage.page.context.storage_state()
        )

        try:
            page = context.new_page()

            new_main_page = MainPage(page)
            new_cart_page = CartPage(page)

            new_main_page.open()
            new_main_page.check_loaded()
            time.sleep(1)

            new_main_page.header.open_cart_page()
            new_cart_page.check_loaded()
            new_cart_page.check_cart_with_products()
            new_cart_page.check_products(expected_products)

        finally:
            context.close()
