from .base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import time
from typing import Optional, Dict

class HomePage2(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_title_id = "productTV"
        self.base_product_xpath = (
            '//android.widget.TextView[@content-desc="Product Title" and @text="<PRODUTO>"]'
        )