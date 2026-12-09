from base_page.basepage import BASEPAGE

class FIRMWARE(BASEPAGE):
    fw_tab="#firmware-update-tab"
    fw_ver=".btn.light-gray-bg.firmware-status-btn"
    fw_ug = "#upgrade-button"
    def __init__(self, page):
        super().__init__(page)

    def firmware_tab(self):
        self.click(self.fw_tab)

    def fw_version(self):
        self.click(self.fw_ver) 

    def fw_upgrade(self):
        self.click(self.fw_ug)       