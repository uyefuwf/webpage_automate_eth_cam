import pytest
from pages.system_info import System_info
from pages.login_page import LoginPage
from pages.dashboard_page import Dash_Board
from pages.accounts_page import AccountPage
from pages.log_page import LOGPAGE
from pages.firmware import FIRMWARE
from pages.network_page import NETWORK




@pytest.fixture
def login_page(page):
    return LoginPage(page)

    

@pytest.fixture
def dashboard(page):
    return Dash_Board(page)

@pytest.fixture
def systeminfo(page):
    return System_info(page)

@pytest.fixture
def account(page):
    return AccountPage(page)

@pytest.fixture
def logpage(page):
    return LOGPAGE(page)

@pytest.fixture
def firmware_page(page):
    return FIRMWARE(page)

@pytest.fixture
def network_cf(page):
    return NETWORK(page)    

