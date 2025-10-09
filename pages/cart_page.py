from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class CartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.cart_page_title_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/productTV")'
        self.product_name_on_cart_page = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/titleTV")'
        self.product_price_on_cart_page = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/priceTV")'
        self.product_quantity_on_cart_page = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/noTV")'
        self.total_quantity_on_cart_page = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/itemsTV")'
        self.total_price_on_cart_page = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/totalPriceTV")'
        self.proceed_to_checkout_button = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cartBt")'

    def get_title_on_cart_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.cart_page_title_element)
    
    def get_product_name_on_cart_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.product_name_on_cart_page)
    
    def get_unit_price_on_cart_page(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.product_price_on_cart_page)
        return float(n.replace("$", "").strip())
    
    def get_product_quantity_on_cart_page(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.product_quantity_on_cart_page)
        return int(n)
    
    def get_total_quantity_on_cart_page(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.total_quantity_on_cart_page)
        n = n.lower()
        for palavra in ["items", "item", "iten", "itens", "s", " "]:
            n = n.replace(palavra, "")
        return int(n)
        
    def get_total_price_on_cart_page(self):
        n = self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.total_price_on_cart_page)
        actual_price = n.replace("$", "").strip()
        return float(actual_price)
    
    def get_expected_total_price(self, a, b):
        total_price = a * b
        return float(total_price)
    
    def click_proceed_to_checkout(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.proceed_to_checkout_button)
        time.sleep(1)