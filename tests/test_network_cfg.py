from config.config import Username,Password
import json
import pytest
from playwright.sync_api import expect
def test_network(login_page,network_cf):
    login_page.login(Username,Password)
    network_cf.network_page()
    expect(network_cf.page.get_by_text("DHCP Mode",exact=True)).to_be_visible()
    expect(network_cf.page.get_by_text("Date and Time",exact=True)).to_be_visible()
    expect(network_cf.page.get_by_text("Set Date and Time",exact=True)).to_be_visible()
    expect(network_cf.page.get_by_text("Current Device Time",exact=True)).to_be_visible()
    
def test_dhcp(login_page,network_cf):
    login_page.login(Username,Password)
    network_cf.network_page()
    network_cf.network_dhcp()
    network_cf.page.locator(".btn.green-bg.static-ip-submit-btn").click()

@pytest.mark.static
def test_network_static(login_page,network_cf):
    login_page.login(Username,Password)
    network_cf.network_page()
    path="/home/rxx02/hudl/web_automate/config/data.json"
    with open(path,"r") as net:
        data = json.load(net)
        network= data["network_confg"]
    network_cf.page.locator("#dhcpmode").select_option("0")
    network_cf.page.locator("#ipaddress").fill(network["ip"])
    network_cf.page.locator("#subnetmask").fill(network["subnet"])
    network_cf.page.locator("#defaultgateway").fill(network["gate_way"])
    network_cf.page.locator(".btn.green-bg.static-ip-submit-btn").click()
    expect(network_cf.page.get_by_text(f'You are about to change the IP address to {network["ip"]}. You will temporarily lose access to this page. Reconnect using the new IP address after configuration.'))
    network_cf.page.locator("#popupOkBtn").click()


@pytest.mark.dhcp

def test_dhcp(login_page,network_cf):
    login_page.login(Username,Password)
    network_cf.network_page()
    network_cf.page.locator("#dhcpmode").select_option("1")
    network_cf.page.locator(".btn.green-bg.static-ip-submit-btn").click()
    expect(network_cf.page.locator(".popup-container.popup-success")).to_be_visible()


        