import json
import pytest
from pathlib import Path
import time
from pages.home_page2 import HomePage2

a = 1
@pytest.mark.usefixtures("load_capabilities")
def test_appium_automacao(driver, load_capabilities):
    # 1 - Start the application and ensure that the home screen has loaded.
    return 