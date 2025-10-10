from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.checkout_title = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/checkoutTitleTV")'
        self.shipping_address_subtitle = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterShippingAddressTV")'

    def get_title_on_checkout_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.checkout_title)
    
    def get_subtitle_on_checkout_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.shipping_address_subtitle)
    
    def click_login_button(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.login_page_login_button)
        time.sleep(1)

