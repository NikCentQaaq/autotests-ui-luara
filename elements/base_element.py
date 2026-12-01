import allure
from playwright.sync_api import  Locator, expect
from tools.logger import get_logger


logger = get_logger('BASE_ELEMENT')


class BaseElement:
    def __init__(self, locator: Locator, name: str):
        self.locator = locator
        self.name = name

    @property
    def type_of(self):
        return self.__class__.__name__



    def get_locator(self, nth: int = 0) -> Locator:
        """
        Возвращает Locator с указанным индексом.
        """

        step = f'Получение локатора элемента "{self.name}" с индексом "{nth}"'

        with allure.step(step):
            logger.info(step)
            return self.locator.nth(nth)



    def click(self, nth: int=0):

        step = f'Клик {self.type_of} "{self.name}"'

        with allure.step(step):

            locator = self.get_locator(nth)
            logger.info(step)

            locator.click()


    def check_visible(self, nth: int=0):

        step = f'Проверка, что {self.type_of} "{self.name}" виден'

        with allure.step(step):

             locator = self.get_locator(nth)
             logger.info(step)

             expect(locator).to_be_visible()


    def check_have_text(self, text: str, nth: int=0):

        step = f'Проверка, что {self.type_of} "{self.name}" имеет текст "{text}"'

        with allure.step(step):

            locator = self.get_locator(nth)
            logger.info(step)

            expect(locator).to_have_text(text)



    def check_contain_text(self, text: str, nth: int=0):

        step = f'Проверка, что {self.type_of} "{self.name}" содержит текст "{text}"'

        with allure.step(step):
            locator = self.get_locator(nth)
            logger.info(step)

            expect(locator).to_contain_text(text)

    def get_text(self, nth: int=0) -> str:
        step = f'Получение текста {self.type_of} "{self.name}"'
        with allure.step(step):
            locator = self.get_locator(nth)
            expect(locator).to_be_visible()
            text = locator.inner_text().strip()

            logger.info(f'Получен текст "{text}"')
            return text


    @allure.step("Проверка существования элемента по локатору")
    def exists(self, nth: int = 0) -> bool:
        try:
            expect(self.get_locator(nth)).to_be_visible(timeout=3000)
            return True
        except AssertionError:
            return False



    def check_not_visible(self, nth: int=0):
        step = f'Проверка, что {self.type_of} "{self.name}" Не виден'

        with allure.step(step):
            locator = self.get_locator(nth)
            logger.info(step)

            expect(locator).not_to_be_visible()









