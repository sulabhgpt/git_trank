
class weblinks:
    def __init__(self,page):
        self.page=page
        self.contus=page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')
        self.portfolio=page.locator('(//a[text()="Portfolio"])[1]')    
   
        self.web=page.locator('//a[@href="https://www.tranktechnologies.com/web-development-company"]')
        self.cms=page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')
        self.ecom1=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')

        self.acc1=page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[1]')  
        self.website=page.locator('//a[@href="https://www.tranktechnologies.com/website-development-company"]')    
        
        self.cwp=page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')
        self.ui=page.locator('//a[@href="https://www.tranktechnologies.com/ui-ux-design-company"]')
        self.mob_app=page.locator('//a[@href="https://www.tranktechnologies.com/mobile-app-design-company"]')
        self.resp=page.locator('//a[@href="https://www.tranktechnologies.com/responsive-web-design-company"]')
        self.brand=page.locator('//a[@href="https://www.tranktechnologies.com/brand-identity-design-services-company"]')
        self.app_dev=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')
        self.ios_app=page.locator('(//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"])[1]')
        self.and_app=page.locator('(//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"])[1]')
        
        self.acc2=page.locator('(//i[@class="fa fa-chevron-down text-red-2"])[2]')
        self.and1=page.locator('(//a[@href="https://www.tranktechnologies.com/android-app-development-company"])[1]')
        self.and2=page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[2]')

        self.hybrid=page.locator('(//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"])[1]')
        self.cross=page.locator('(//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"])[1]')
        self.prog=page.locator('(//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"])[1]')
        self.portf=page.locator('//a[text()="Portfolio"]')
        self.dwn_pot=page.locator('//a[@href="/assets/trank-profile.pdf"]')
        
        self.graphics=page.locator('(//a[@href="https://www.tranktechnologies.com/graphic-design-company"])[1]')
        self.logo=page.locator('(//a[@href="https://www.tranktechnologies.com/logo-design-company"])[1]')
        self.banner=page.locator('(//a[@href="https://www.tranktechnologies.com/banner-design-company"])[1]')
        self.packaging=page.locator('(//a[@href="https://www.tranktechnologies.com/packaging-design-company"])[1]')
        self.cards=page.locator('(//a[@href="https://www.tranktechnologies.com/business-cards-design-company"])[1]')

        
        # connect with us
        self.freequote=page.locator('(//a[text()="Get a Free Quote"])[1]')
        self.touch=page.locator('(//a[text()="Get a Free Quote"])[2]')
        self.call=page.locator('(//a[@href="tel:+14133063072"])[3]')
        self.mail=page.locator('(//a[@href="mailto:info@tranktechnologies.com"])[2]')
        self.whatsapp=page.locator('(//a[@href="https://api.whatsapp.com/send/?phone=+16469806873&text&type=phone_number&app_absent=0"])[1]')

        # review
        self.tecr=page.locator('(//img[@alt="Tech Reviewer"])[2]')
        self.devr=page.locator('(//img[@alt="Develop4U"])[2]')
        self.selr=page.locator('(//img[@alt="Selected Firms"])[2]')
        self.wadr=page.locator('(//img[@alt="Wadline"])[2]')
        self.semr=page.locator('(//img[@alt="Sem Firms"])[2]')
        self.topr=page.locator('(//img[@alt="Top Software developers"])[2]')
        self.trpr=page.locator('(//img[@alt="Trust Pilot"])[2]')
        self.gfr=page.locator('(//img[@alt="Good Firms"])[2]')
        self.clr=page.locator('(//img[@alt="Clutch"])[2]')

        # self.review=[tecr,devr,selr,wadr,semr,topr,trpr,gfr,clr]


        self.weblinks1=[self.web,self.cms,self.ecom1,self.cwp]
        self.weblinks2=[self.ui,self.mob_app,self.resp,self.brand]
        self.weblinks3=[self.app_dev,self.ios_app,self.and_app,self.hybrid,self.cross,self.prog]
        self.weblinks4=[self.portf,self.graphics,self.logo,self.banner,self.packaging,self.cards]

        self.connect=[self.freequote,self.touch,self.call,self.mail,self.whatsapp]
        self.review=[self.tecr,self.devr,self.selr,self.wadr,self.semr,self.topr,self.trpr,self.gfr,self.clr]
    
    def weblink1_options_clicking(self):
        self.portfolio.click()
        self.page.wait_for_load_state("load")
        for i in self.weblinks1:
            i.click()
            # page.wait_for_timeout(2000)
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def weblink2_options_clicking(self):
        self.portfolio.click()
        self.page.wait_for_load_state("load")
        for i in self.weblinks2:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def weblink3_options_clicking(self):
        self.portfolio.click()
        self.page.wait_for_load_state("load")
        for i in self.weblinks3:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def weblink4_options_clicking(self):
        self.portfolio.click()
        self.page.wait_for_load_state("load")
        for i in self.weblinks4:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
            self.page.wait_for_timeout(2000)

    def review_clicking(self):
         self.portfolio.click()
         self.page.wait_for_load_state(state="load")
         for i in self.review:
            with self.page.context.expect_page() as new_page_info:
                i.click()
                new_tab = new_page_info.value
                new_tab.wait_for_load_state("load", timeout=80000)
                # new_tab.wait_for_timeout(2000)
                new_tab.close()
