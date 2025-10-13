import time
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        # Initialize WebDriverWait with a 10-second timeout
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def find_elements_size(self, by, locator):
        a = self.driver.find_elements(by, locator)
        return len(a)

    def click_element(self, by, locator):
        self.wait_for_element_to_be_clickable(by, locator).click()

    def send_keys_to_element(self, by, locator, text):
        # Wait for the element to be visible, then send keys
        self.wait_for_visibility_of_element(by, locator).clear().send_keys(text)

    def get_element_text(self, by, locator):
        return self.find_element(by, locator).text

    def is_element_displayed(self, by, locator):
        try:
            return self.find_element(by, locator).is_displayed()
        except:
            return False
        
    def wait_for_visibility_of_element(self, by, locator):
        # Waits up to 10s for an element to be visible on the screen
        return self.wait.until(EC.visibility_of_element_located((by, locator)))

    def wait_for_element_to_be_clickable(self, by, locator):
        # Waits up to 10s for an element to be visible and enabled
        return self.wait.until(EC.element_to_be_clickable((by, locator)))
        
    def scroll_screen_down(self, percent: float = 0.8):
        """Scrolla a tela toda pra BAIXO. percent entre 0 e 1."""
        size = self.driver.get_window_size()
        self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": 0,
                "top": size["height"] * 0.3,
                "width": size["width"],
                "height": size["height"] * 0.5,
                "direction": "down",
                "percent": percent,
            },
        )
        time.sleep(0.5)

    def scroll_screen_up(self, percent: float = 0.8):
        """Scrolla a tela toda pra CIMA. percent entre 0 e 1."""
        size = self.driver.get_window_size()
        self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": 0,
                "top": size["height"] * 0.3,
                "width": size["width"],
                "height": size["height"] * 0.5,
                "direction": "up",
                "percent": percent,
            },
        )
        time.sleep(0.5)

    def get_button_state(self, by, locator):
        return self.find_element(by, locator).get_attribute('enabled')