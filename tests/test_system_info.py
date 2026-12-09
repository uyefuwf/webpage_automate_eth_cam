from playwright.sync_api import expect
from config.config import Username,Password

def test_system_info(login_page, systeminfo):
    login_page.login(Username,Password)
    systeminfo.system_info_page()
    expect(systeminfo.page.locator(systeminfo.system_info)).to_be_visible()

def test_system_info_data(login_page, systeminfo):
    login_page.login(Username,Password)
    systeminfo.system_info_page()
    for label in systeminfo.get_system_info_text():
        expect(systeminfo.page.get_by_text(label, exact=True)).to_contain_text(label)
     

