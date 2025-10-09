from .base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import time

class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_title_id = "productTV"
        self.base_backpack_xpath = '//android.widget.TextView[@content-desc="Product Title" and @text="Sauce Labs Backpack'
    
    def get_home_page_title(self):
        return self.get_element_text(AppiumBy.ID, self.product_title_id)
    
    def get_product_price_on_home_page(self, name=""):
        # pega o preço (following-sibling do título)
        if name:
            full_xpath = f'{self.base_backpack_xpath} ({name})"]'
        else:
            full_xpath = f'{self.base_backpack_xpath}"]'
        price_xpath = f'{full_xpath}/following-sibling::android.widget.TextView[1]'
        return self.get_element_text(AppiumBy.XPATH, price_xpath)

    def select_backpack(self, name=""):
        # pega a imagem (preceding-sibling do título) e clica
        if name:
            full_xpath = f'{self.base_backpack_xpath} ({name})"]'
        else:
            full_xpath = f'{self.base_backpack_xpath}"]'
        image_xpath = f'{full_xpath}/preceding-sibling::android.widget.ImageView[1]'
        self.click_element(AppiumBy.XPATH, image_xpath)
        time.sleep(0.5)

    def get_backpack_title(self, name=""):
        # retorna o nome completo do item
        if name:
            full_xpath = f'{self.base_backpack_xpath} ({name})"]'
        else:
            full_xpath = f'{self.base_backpack_xpath}"]'
        return self.get_element_text(AppiumBy.XPATH, full_xpath)

# class HomePage(BasePage):
#     def __init__(self, driver):
#         super().__init__(driver)
#         self.product_title_id = "productTV"
#         self.backpack_name_xpath = '//android.widget.TextView[@content-desc="Product Title" and @text="Sauce Labs Backpack'
#         self.backpack_image_xpath = ""

#     def get_home_page_title(self):
#         return self.get_element_text(AppiumBy.ID, self.product_title_id)
    
#     def get_product_price_on_home_page(self):
#         return self.get_element_text(AppiumBy.XPATH, self.)

#     def select_backpack(self, name):
#         if(name == "orange"):
#             added_xpath = " (orange)"
#         elif(name == "red"):
#             added_xpath = " (red)"
#         elif(name == ""):
#             added_xpath = ""
#         concatenated_xpath = name + '"]'
#         self.backpack_name_xpath += concatenated_xpath
#         self.click_element(AppiumBy.XPATH, self.backpack_image_xpath)
#         self.backpack_image_xpath = f'{self.backpack_name_xpath}/preceding-sibling::*'

#     def get_backpack_element(self):
#         return self.get_element_text(AppiumBy.XPATH, self.product_title_id)