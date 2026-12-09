from playwright.sync_api import expect
from config.config import Username,Password

def test_logpage(login_page,logpage):
    login_page.login(Username,Password)
    logpage.log_page()
    containt_dwld=logpage.page.get_by_text("Download log file")
    containt_del=logpage.page.get_by_text("Delete log file")
    expect(containt_dwld).to_be_visible()
    expect(containt_dwld).to_contain_text("Download log file")
    expect(containt_del).to_be_visible()
    expect(containt_del).to_contain_text("Delete log file")


def test_download(login_page,logpage):
    login_page.login(Username,Password)
    logpage.log_page()
    logpage.log_download()
    expect(logpage.page.get_by_text("Log download failed: Network response was not ok: Internal Server Error",exact=True)).to_be_visible()
    expect(logpage.page.get_by_text("Download Failed",exact=True)).to_be_visible()
    logpage.page.locator("#popupOkBtn").click()
    containt_dwld=logpage.page.get_by_text("Download log file")
    containt_del=logpage.page.get_by_text("Delete log file")
    expect(containt_dwld).to_be_visible()
    expect(containt_dwld).to_contain_text("Download log file")
    expect(containt_del).to_be_visible()
    expect(containt_del).to_contain_text("Delete log file")


def test_delete_log(login_page, logpage):
    login_page.login(Username, Password)
    logpage.log_page()
    # Open delete confirmation popup
    logpage.log_delete()

    # Validate confirmation popup
    expect(logpage.page.get_by_text("Delete Logs", exact=True)).to_be_visible()

    expect(logpage.page.get_by_text(
        "Are you sure you want to delete all log files?", exact=True
    )).to_be_visible()

    # Confirm deletion inside popup
    logpage.page.locator("#popupOkBtn").click()

    # Validate failure popup
    expect(logpage.page.get_by_text("Delete Failed", exact=True)).to_be_visible()

    expect(logpage.page.get_by_text(
        "Log deletion failed: Network response was not ok: Internal Server Error",
        exact=True
    )).to_be_visible()

    # Dismiss failure popup
    logpage.page.locator("#popupOkBtn").click()
    containt_dwld=logpage.page.get_by_text("Download log file")
    containt_del=logpage.page.get_by_text("Delete log file")
    expect(containt_dwld).to_be_visible()
    expect(containt_dwld).to_contain_text("Download log file")
    expect(containt_del).to_be_visible()
    expect(containt_del).to_contain_text("Delete log file")