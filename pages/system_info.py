from base_page.basepage import BASEPAGE
class System_info(BASEPAGE):
    device_name="Device Name"
    device_serial="Serial Number"
    firmware_version="Firmware Version"
    mac_address="MAC Address"
    ip_address="IP Address"
    ip_addr_mode="IP Address Mode"
    webpage_ver="Web App Version"

    system_info="#home-tab"
    def __init__(self, page):
        super().__init__(page)


    def system_info_page(self):
        self.click(self.system_info)

    def get_system_info_text(self):
        return [self.device_name,self.device_serial,self.firmware_version,self.mac_address,self.ip_address,self.ip_addr_mode,self.webpage_ver]  
    