from base_page.basepage import BASEPAGE
from playwright.sync_api import expect

class Dash_Board(BASEPAGE):
    system_info="#home-tab"
    accounts="#accounts-tab"
    network_tab= "#network-config-tab"
    video_camera="#camera-video-config-tab"
    firmware_update= "#firmware-update-tab"
    log_tab="#system-log-tab"
    camera_status=".camera-status-online"
    def __init__(self, page):
        super().__init__(page)

    def dashboard(self):
        return [self.system_info,self.accounts,self.network_tab,self.video_camera,self.firmware_update,self.log_tab,self.camera_status]

    def get_camera_status(self):
        return self.page.locator(self.camera_status).inner_text()

