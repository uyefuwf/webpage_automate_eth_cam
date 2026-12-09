
import pytest
from playwright.sync_api import expect
from config.config import Username, Password,fw_ver


@pytest.mark.func
def test_firware_page(login_page,firmware_page):
    login_page.login(Username,Password)
    firmware_page.firmware_tab()
    expect(firmware_page.page.get_by_text("Follow these steps to do the software upgrade",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("Upload the ZIP file")).to_be_visible()
    expect(firmware_page.page.get_by_text("Click the upgrade button to start the upgrade process",exact=True)).to_be_visible()

@pytest.mark.func
@pytest.mark.smoke
def test_fw_version(login_page,firmware_page):
    login_page.login(Username,Password)
    firmware_page.firmware_tab()
    firmware_page.fw_version()
    expect(firmware_page.page.locator("#firmware-version")).to_contain_text(fw_ver)
    expect(firmware_page.page.get_by_text("Current Firmware Version",exact=True)).to_be_visible()
    firmware_page.page.locator("#close-dialog").click()
    expect(firmware_page.page.get_by_text("Follow these steps to do the software upgrade",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("Upload the ZIP file")).to_be_visible()
    expect(firmware_page.page.get_by_text("Click the upgrade button to start the upgrade process",exact=True)).to_be_visible()

@pytest.mark.func
@pytest.mark.skip
def test_firware_update(login_page,firmware_page):
    fw_path= "/home/rxx02/hudl/RouteCAM_P_CU85_CHLC_BX_H01R1_25112026_R01_RC6/RouteCAM_P_CU85_CHLC_BX_H01R1/Firmware/firmware_14.0.29.zip"
    with open(fw_path,"rb") as f:
        update_file=f.read()
    login_page.login(Username,Password)
    firmware_page.firmware_tab()
    firmware_page.page.get_by_role("button",name="firmware").click()
    firmware_page.page.locator("#file-upload").set_input_files(fw_path)
    firmware_page.fw_upgrade()
    expect(firmware_page.page.get_by_text("Upgrading firmware... This may take several minutes. Please do not refresh or navigate away from the page.",exact=True)).to_be_visible(timeout=300000)

@pytest.mark.xfail("file path incorrect")
def test_invalid_fw(login_page,firmware_page):
    fw_path= "/home/rxx02/hudl/RouteCAM_P_CU85_CHLC_BX_H01R1_25112026_R01_RC6/RouteCAM_P_CU85_CHLC_BX_H01R1/Firmware"
    with open(fw_path,"rb") as f:
            update_file=f.read()
    login_page.login(Username,Password)   
    firmware_page.firmware_tab()
    firmware_page.page.get_by_role("button",name="firmware").click()
    firmware_page.page.locator("#file-upload").set_input_files(fw_path)
    firmware_page.fw_upgrade()
    expect(firmware_page.page.get_by_text("Invalid File",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("Please select a valid firmware ZIP file.",exact=True)).to_be_visible()
    firmware_page.page.locator("#popupOkBtn").click()
    expect(firmware_page.page.get_by_text("Follow these steps to do the software upgrade",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("Upload the ZIP file")).to_be_visible()
    expect(firmware_page.page.get_by_text("Click the upgrade button to start the upgrade process",exact=True)).to_be_visible()

@pytest.mark.negative
def test_invalid_fw(login_page,firmware_page):
    login_page.login(Username,Password)
    firmware_page.firmware_tab()
    firmware_page.fw_upgrade()
    expect(firmware_page.page.get_by_text("Please select a firmware file.",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("No File Selected",exact=True)).to_be_visible()
    firmware_page.page.locator("#popupOkBtn").click()
    expect(firmware_page.page.get_by_text("Follow these steps to do the software upgrade",exact=True)).to_be_visible()
    expect(firmware_page.page.get_by_text("Upload the ZIP file")).to_be_visible()
    expect(firmware_page.page.get_by_text("Click the upgrade button to start the upgrade process",exact=True)).to_be_visible()
    











