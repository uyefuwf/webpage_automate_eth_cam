from playwright.sync_api import expect
from base_page.basepage import BASEPAGE
from config.config import Base_URL

class LoginPage(BASEPAGE):
    username="#username"
    password="#password"
    Login ="#signInButton"
    dashboard="Image"
    profile=".profile-container.flex-hv-center"
    sign_out="Sign out"
    login_page="SIPHAI-DZ800 Web Console"
    def __init__(self, page):
        super().__init__(page)

    def login(self,username,password):
        self.navigate(URL=Base_URL)
        self.fill(self.username,username)
        self.fill(self.password,password)
        self.click(self.Login)
        expect(self.page.get_by_role("button",name=self.dashboard)).to_be_visible()    
    
    def login_out(self,username,password):
        self.navigate(URL=Base_URL)
        self.fill(self.username,username)
        self.fill(self.password,password)
        self.click(self.Login)
        self.click(self.profile)
        self.page.get_by_text(self.sign_out).click()
        expect(self.page.get_by_role("heading", name=self.login_page)).to_be_visible()
