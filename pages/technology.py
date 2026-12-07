class technology:
    def __init__(self,page):
        self.page=page
               
        # Technologies
        self.tech=page.locator('(//a[text()="Technologies"])[1]')

        # Technologies - eComm Developement 
        self.ecom=page.locator('//strong[text()="eCommerce Development"]')
        self.e1=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        self.e2=page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        self.e3=page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        self.e4=page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        self.e5=page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        self.e6=page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        self.e7=page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        self.e8=page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        self.e9=page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        self.e10=page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        self.e11=page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        self.e12=page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        self.e13=page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        self.e14=page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        self.e15=page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        self.e16=page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
        self.e17=page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')

        

        # Technologies - Mobile app
        self.mobile=page.locator('//strong[text()="Mobile App Development"]')
        self.m1=page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        self.m2=page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        self.m3=page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')
        self.m4=page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        self.m5=page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        self.m6=page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        self.m7=page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        self.m8=page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')



        # Technologies - AI
        self.ai=page.locator('//strong[text()="Artificial Intelligence"]')

        self.ecom_opt=[self.e1,self.e2,self.e3,self.e4,self.e5,self.e6,self.e7,self.e8,self.e9,self.e10,self.e11,self.e12,self.e13,self.e14,self.e15,self.e16,self.e17]
        self.mob=[self.m1,self.m2,self.m3,self.m4,self.m5,self.m6,self.m7,self.m8]

    def ecom_option_clicking(self):
        for i in self.ecom_opt:
            self.tech.hover()
            self.ecom.hover()
            print(f"{self.tech.inner_text()} - {self.ecom.inner_text()} :{i.inner_text()}")
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()

    def mob_option_click(self):
        for i in self.mob:
            self.tech.hover()
            self.mobile.hover()
            print(f"{self.tech.inner_text()} - {self.mobile.inner_text()} :{i.inner_text()}")
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
