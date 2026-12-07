from config import BASE_URL


class country:

    def __init__(self,page):
        self.page=page
        self.cdd=page.locator('//select[@id="countrySelector"]')
        self.cnt=self.cdd.locator("option")
        self.cntry=self.cnt.count()

    def country_option_clicking(self):
        for i in range(self.cntry) :
            self.cdd.select_option(index=i)
            self.page.wait_for_load_state("load")
            self.page.wait_for_timeout(4000)    
        self.page.locator('//select[@id="countrySelector"]').select_option("India")
        self.page.goto(BASE_URL)
    