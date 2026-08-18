import os
import sys


class TestData:
    BROWSER = os.environ.get('BROWSER', 'chrome').lower()

    # project base and drivers directory
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    DRIVERS_DIR = os.path.join(BASE_DIR, 'drivers')

    if sys.platform.startswith('win'):
        CHROME_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'chromedriver.exe')
        FIREFOX_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'geckodriver.exe')
    elif sys.platform.startswith('darwin'):
        CHROME_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'chromedriver_mac')
        FIREFOX_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'geckodriver_mac')
    else:
        # assume linux/unix
        CHROME_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'chromedriver')
        FIREFOX_EXECUTABLE_PATH = os.path.join(DRIVERS_DIR, 'geckodriver')

    URL = 'https://opensource-demo.orangehrmlive.com/'
    USERNAME = 'Admin'
    PASSWORD = 'Admin123'

    IMPLICIT_WAIT = 10
