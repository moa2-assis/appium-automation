from .base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import time
from typing import Optional, Dict

class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_title_id = "productTV"
        self.base_product_xpath = (
            '//android.widget.TextView[@content-desc="Product Title" and @text="<PRODUTO>"]'
        )

    def _resolve_name(self, name: str, load_capabilities: Optional[Dict] = None) -> str:
        """Se name vier vazio, tenta pegar do JSON em Products.name."""
        if name:
            return name
        if load_capabilities:
            return load_capabilities["Products"]["name"]
        return "Sauce Labs Backpack"

    def _title_xpath(self, product_full_name: str) -> str:
        """Substitui o placeholder pelo nome completo do produto."""
        return self.base_product_xpath.replace("<PRODUTO>", product_full_name)

    def get_home_page_title(self):
        return self.get_element_text(AppiumBy.ID, self.product_title_id)

    def select_backpack(
        self, name: str = "", load_capabilities: Optional[Dict] = None
    ):
        """Seleciona o item clicando na imagem (preceding-sibling do título)."""
        if not name and load_capabilities:
            name = load_capabilities["Products"]["name"]

        full_xpath = self.base_product_xpath.replace("<PRODUTO>", name)
        image_xpath = f'{full_xpath}/preceding-sibling::android.widget.ImageView[1]'
        self.click_element(AppiumBy.XPATH, image_xpath)

    def get_backpack_title(
        self, name: str = "", load_capabilities: Optional[Dict] = None
    ):
        """Retorna o texto do título do produto."""
        if not name and load_capabilities:
            name = load_capabilities["Products"]["name"]
        full_xpath = self.base_product_xpath.replace("<PRODUTO>", name)
        return self.get_element_text(AppiumBy.XPATH, full_xpath)

    def get_product_price_on_home_page(
        self, name: str = "", load_capabilities: Optional[Dict] = None
    ):
        """Retorna o preço do produto (following-sibling do título)."""
        if not name and load_capabilities:
            name = load_capabilities["Products"]["name"]
        full_xpath = self.base_product_xpath.replace("<PRODUTO>", name)
        price_xpath = f'{full_xpath}/following-sibling::android.widget.TextView[1]'
        return self.get_element_text(AppiumBy.XPATH, price_xpath)