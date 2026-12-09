from base_page.basepage import BASEPAGE

class LOGPAGE(BASEPAGE):
    lgpage = "#system-log-tab"
    log_dwld= "#download-log-button"
    log_del= "#delete-log-button"
    def __init__(self, page):
        super().__init__(page)

    def log_page(self):
        self.click(self.lgpage)

    def log_download(self):
        self.click(self.log_dwld)

    def log_delete(self):
        self.click(self.log_del)    


