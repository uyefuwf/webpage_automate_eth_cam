from playwright.sync_api import sync_playwright,expect
from config.config import Username,Password,new_name
import pytest


@pytest.mark.parametrize(("username","passwrd","expected"),[("raghav","Econsys@123","User added successfully"),("ragn","Econsys@123","User added successfully"),("ragn","Econsys@123","Username already exists"),("ragh","Econsys@123","User added successfully"),("ragnor","Econsys@123","User added successfully"),("ragno","Econsys@123","Maximum user count reached")])
def test_MAX(login_page,account,username,passwrd,expected):
    login_page.login(Username,Password)
    account.Add_user(username,passwrd)
    expect(account.page.locator("#popupMessage")).to_contain_text(expected)

@pytest.mark.parametrize("option",[("raghav"),("ragh"),("ragn"),("ragnor")])
def test_del_user(login_page,account,option):
    login_page.login(Username,Password)
    account.del_user(option)
    account.page.locator(".popup-btn.popup-btn-primary").click()
    expect(account.page.get_by_text(f'User "{option}" deleted successfully.',exact=True)).to_be_visible()
        

def test_del_without_usr(login_page,account):
    login_page.login(Username,Password)
    account.del_user()
    expect(account.page.get_by_text("Please select a user to delete.", exact=True)).to_be_visible()
    account.page.locator(".popup-btn.popup-btn-primary").click()




