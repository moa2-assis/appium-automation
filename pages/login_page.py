from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.login_page_title = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/loginTV")'
        self.login_page_login_button = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/loginBtn")'
        self.username_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameErrorTV")'
        self.username_text_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameET")'
        self.first_username_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/username1TV")'
        self.password_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/passwordErrorTV")'
        self.password_text_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/passwordET")'
        self.first_password_element = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/password1TV")'

    def get_title_on_login_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.login_page_title)
    
    def click_login_button(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.login_page_login_button)
        time.sleep(1)

    def get_username_error_text(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.username_error)
    
    def insert_first_username(self):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.username_text_field, self.get_first_username())

    def get_first_username(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.first_username_element)
    
    def get_password_error_text(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.password_error)

    def insert_first_password(self):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.password_text_field, self.get_first_password())

    def get_first_password(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.first_password_element)

