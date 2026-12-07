import pytest
from pages.system_info import System_info
from pages.login_page import LoginPage
from pages.dashboard_page import Dash_Board
from pages.accounts_page import AccountPage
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