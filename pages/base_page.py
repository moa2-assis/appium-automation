from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def click_element(self, by, locator):
        self.find_element(by, locator).click()

    def send_keys_to_element(self, by, locator, text):
        element = self.find_element(by, locator)
        element.clear()
        element.send_keys(text)

    def get_element_text(self, by, locator):
        return self.find_element(by, locator).text

    def is_element_displayed(self, by, locator):
        try:
            return self.find_element(by, locator).is_displayed()
        except:
            return False
        
    def scroll_screen_up(self, driver):
        size = self.driver.get_window_size()
        screen_width = size['width']
        screen_height = size['height']
        driver.execute_script("mobile: scrollGesture", {
        "left": 0,
        "top": screen_height * 0.3,
        "width": screen_width,
        "height": screen_height * 0.5,
        "direction": "up",
        "percent": 1.0
        })
        time.sleep(1)
    def scroll_screen_down(self, driver):
        size = driver.get_window_size()
        screen_width = size['width']
        screen_height = size['height']
        size = self.driver.get_window_size()
        screen_width = size['width']
        screen_height = size['height']
        driver.execute_script("mobile: scrollGesture", {
        "left": 0,
        "top": screen_height * 0.3,
        "width": screen_width,
        "height": screen_height * 0.5,
        "direction": "down",
        "percent": 1.0
        })
        time.sleep(1)

    def get_button_state(self, by, locator):
        return self.find_element(by, locator).get_attribute('enabled')