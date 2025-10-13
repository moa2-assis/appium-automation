from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class ReviewOrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.review_your_order_title = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/checkoutTitleTV")'
        self.review_your_order_subtitle = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterShippingAddressTV")'
        self.review_product_name = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/titleTV")'
        self.review_product_price = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/priceTV")'

    def get_title_on_review_your_order_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.review_your_order_title)
    
    def get_subtitle_on_review_your_order_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.review_your_order_subtitle)
    
    def get_product_name(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.review_product_name)
    
    def get_product_price(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.review_product_price)
    def return_numeric_product_price(self):
        a = self.get_product_price(self).replace("$", "").strip()
        return a
