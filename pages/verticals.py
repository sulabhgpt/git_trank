class verticals:
    def __init__(self,page):
        self.page=page
        # Verticals
        self.ver=page.locator('(//a[@href="#"])[2]')
        
        # Verticals - Trading
        self.trading=page.locator('//strong[text()="Trading"]')
        self.t1=page.locator('(//a[@data-mm-id="1"])[1]')
        self.t2=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        self.t3=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        self.t4=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
        self.t5=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        self.t6=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        self.t7=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        
        # Verticals - Retail and Ecommerce
        self.retail = page.locator('//strong[text()="Retail and Ecommerce"]')
        self.rt1=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
        self.rt2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        
        # Verticals - Healthcare
        self.health=page.locator('//strong[text()="Healthcare"]')
        self.hl1=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        self.hl2=page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        

        # Verticals - Fintech
        self.fintech=page.locator('//strong[text()="Fintech"]')
        self.fi1=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        self.fi2=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        
        # Verticals - Custom App
        self.custom_app=page.locator('//strong[text()="Custom App"]')
        self.cus1=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        self.cus2=page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        self.cus3=page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        self.cus4=page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        self.cus5=page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        self.cus6=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        self.cus7=page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        self.cus8=page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        self.cus9=page.locator('(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
    
        self.trd=[self.t1,self.t2,self.t3,self.t4,self.t5,self.t6,self.t7]  
        self.rtl=[self.rt1,self.rt2]
        self.hlt=[self.hl1,self.hl2]
        self.fint=[self.fi1,self.fi2]
        self.cus=[self.cus1,self.cus2,self.cus3,self.cus4,self.cus5,self.cus6,self.cus7,self.cus8,self.cus9]


         
    def trading_options_clicking(self):
        for i in self.trd:
                self.ver.hover()
                self.trading.hover()
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()

    def retail_options_clicking(self):
         for i in self.rtl:
                self.ver.hover()
                self.retail.hover()
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
    
    def health_options_clicking(self):
        for i in self.hlt:
            self.ver.hover()
            self.health.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def fintech_options_clicking(self):
        for i in self.fint:
            self.ver.hover()
            self.fintech.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def custom_options_clicking(self):
        for i in self.cus:
            self.ver.hover()
            self.custom_app.hover()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
