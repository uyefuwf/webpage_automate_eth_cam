import pytest
from pages.system_info import System_info
from pages.login_page import LoginPage
from pages.dashboard_page import Dash_Board
from pages.accounts_page import AccountPage
from pages.log_page import LOGPAGE
from pages.firmware import FIRMWARE
from pages.network_page import NETWORK

import requests
from config.config import Base_URL


@pytest.fixture(scope="session", autouse=True)
def webui_precondition():

    print(f"\nChecking WebUI availability: {Base_URL}")

    try:
        response = requests.get(Base_URL, timeout=5)

        if response.status_code >= 500:
            pytest.exit(
                f"WebUI server error: HTTP {response.status_code}",
                returncode=1
            )

        print(f"WebUI is reachable. HTTP {response.status_code}")

    except requests.RequestException as error:
        pytest.exit(
            f"WebUI is not reachable: {error}",
            returncode=1
        )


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

