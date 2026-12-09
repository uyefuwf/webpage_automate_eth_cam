from base_page.basepage import BASEPAGE
class NETWORK(BASEPAGE):
    networktab="#network-config-tab"
    dhcp_mode="#dhcpmode"
    ip_addr="#ipaddress"
    subnet= "#subnetmask"
    def_gate="#defaultgateway"

    def __init__(self, page):
        super().__init__(page)

    def network_page(self):
        self.click(self.networktab)

    def network_dhcp(self):
        self.click(self.dhcp_mode).select_option("1")   
