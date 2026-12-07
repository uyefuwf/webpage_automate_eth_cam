from config.config import Username,Password
def test_login(login_page):
    login_page.login(Username,Password)


def test_login_out(login_page):
    login_page.login_out(Username,Password)
