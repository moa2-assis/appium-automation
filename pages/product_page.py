from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class ProductPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.product_page_title_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productTV")'
        self.product_page_plus_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/plusIV")'
        self.product_page_minus_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/minusIV")'
        self.product_page_add_to_cart_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartBt")'
        self.product_page_cart_icon = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartIV")'
        self.product_page_number_of_products_to_add = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/noTV")'
        self.add_to_cart_button_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartBt")'
        self.number_of_cart_items = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartTV")'

    def get_title_on_product_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_title_element)
    
    def increase_quantity(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_plus_element)
        time.sleep(0.5)

    def decrease_quantity(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_minus_element)
        time.sleep(0.5)

    def increase_and_return_difference(self, a):
        a = self.get_product_page_quantity()
        self.increase_quantity()
        time.sleep(0.5)
        b = self.get_product_page_quantity()
        return b - a
    
    def decrease_and_return_difference(self, a):
        a = self.get_product_page_quantity()
        self.decrease_quantity()
        time.sleep(0.5)
        b = self.get_product_page_quantity()
        return a - b

    def set_quantity_to_zero(self):
        while self.get_product_page_quantity() != 0:
            if self.get_product_page_quantity() < 0:
                self.increase_quantity()
                time.sleep(0.5)
            elif self.get_product_page_quantity() > 0:
                self.decrease_quantity()
                time.sleep(0.5)

    def set_quantity_to_2(self):
        while self.get_product_page_quantity() != 2:
            if self.get_product_page_quantity() < 2:
                self.increase_quantity()
                time.sleep(0.5)
            elif self.get_product_page_quantity() > 2:
                self.decrease_quantity()
                time.sleep(0.5)
    
    def get_product_page_quantity(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_number_of_products_to_add)
        return int(n)

    def check_cart_button_state(self):
        return self.get_button_state(AppiumBy.ANDROID_UIAUTOMATOR, self.add_to_cart_button_element)

    def add_to_cart(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_add_to_cart_element)

    def get_number_of_items_on_cart(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.number_of_cart_items)
        return int(n)

    def click_cart_icon(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.product_page_cart_icon)
        time.sleep(1)

    