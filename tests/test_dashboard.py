from playwright.sync_api import expect
from config.config import Username,Password
def test_dash_board(login_page, dashboard):
    login_page.login(Username,Password)
    dashboard.dashboard()

def test_dash_board_out(login_page, dashboard):
    login_page.login(Username,Password)
    for locator in dashboard.dashboard():
        expect(dashboard.page.locator(locator)).to_be_visible()
    expect(dashboard.page.locator(dashboard.camera_status)).to_contain_text("Online")
    assert dashboard.get_camera_status() == "Online"