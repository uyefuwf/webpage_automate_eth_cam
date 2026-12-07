
class BASEPAGE:
    def __init__(self,page):
        self.page=page

    def navigate(self,URL):
        self.page.goto(URL)

    def fill(self,locator,value):
        self.page.locator(locator).fill(value)

    def click(self,locator):
        self.page.locator(locator).click()  

        