from config import BASE_URL


class blogs:
    def __init__(self,page):
        self.page=page

        self.blog=page.locator('(//a[text()="Blog"])[1]')
         # categories section
        self.cat1=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')
        self.cat2=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"]')
        self.cat3=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"]')
        self.cat4=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"]')
        self.cat5=page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"]')
        self.cat6=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')
        self.cat7=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])')
        self.cat8=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')
        self.cat9=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])')
        self.cat10=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])')
        self.cat11=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')
        self.cat12=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')

        self.blog_cat=[self.cat1,self.cat2,self.cat3,self.cat4,self.cat5,self.cat6,self.cat7,self.cat8,self.cat9,self.cat10,self.cat11,self.cat12]

    def blog_option_clicking(self):
        for i in self.blog_cat:
            self.blog.click()
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
        self.page.goto(BASE_URL)
   
