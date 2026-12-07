from base_page.basepage import BASEPAGE

class AccountPage(BASEPAGE):
    accounts="#accounts-tab"
    password= "#currpassword"
    new_password="#newpassword"
    confirm_pass= "#cnfnewpassword"
    button="Change Password"
    cam_con='input[name="cameracontrol"]'
    net_acc='input[name="network"]'
    fw_acc='input[name="firmware_update_access"]'
    add_btn="Add"
    usr_name="#username"
    pass_name="#userpassword"
    select_user="#usernameSelect"
    delete=".btn.red-bg.mr-10"
    edit=".btn.green-bg"
    def __init__(self, page):
        super().__init__(page)


    def Admin_password(self,password,newpass,confpass):
        self.click(self.accounts)
        self.fill(self.password,password)
        self.fill(self.new_password,newpass)
        self.fill(self.confirm_pass,confpass)
        self.click(self.page.get_by_text(self.button))

    def Add_user(self,username,password):
        self.click(self.accounts)
        self.fill(self.usr_name,username)
        self.fill(self.pass_name,password)
        self.page.locator("label.permission-checkbox").filter(has_text="Camera Control").click()
        self.page.locator("label.permission-checkbox").filter(has_text="Network").click()
        self.page.get_by_role("button",name=self.add_btn).click()

    def del_user(self,option=None):
        self.click(self.accounts)
        if option is not None:
            self.page.locator(self.select_user).select_option(option) 
        self.click(self.delete)


        
