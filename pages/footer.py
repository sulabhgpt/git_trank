class footer:

    def __init__(self,page):
        self.page=page
        self.portfolio=page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')
        self.f_career=page.locator('//a[@href="https://www.tranktechnologies.com/careers"]')
        self.f_tc=page.locator('//a[@href="https://www.tranktechnologies.com/terms-and-conditions"]')
        self.f_privacy=page.locator('//a[@href="https://www.tranktechnologies.com/privacy-policy"]')
        self.f_refund=page.locator('//a[@href="https://www.tranktechnologies.com/refund-cancellation-policy"]')

        self.footer=[self.f_career,self.f_tc,self.f_privacy,self.f_refund]

        # Social Media
        self.fb=page.locator('//img[@alt="Facebook"]')
        self.lnk=page.locator('//img[@alt="LinkedIn"]')
        self.insta=page.locator('(//img[@alt="Instagram"])[1]')
        self.pine=page.locator('(//img[@alt="Instagram"])[2]')
        self.tw=page.locator('//img[@alt="Twitter"]')
        self.yt=page.locator('//img[@alt="Youtube"]')
        self.qu=page.locator('//img[@alt="Quora"]')

        self.sm=[self.fb,self.lnk,self.insta,self.pine,self.tw,self.yt,self.qu]

    def footer_option_clicking(self):
        for i in self.footer:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.wait_for_timeout(2000)
            self.page.go_back()

    # def sm_options_clicking(self):
    #     self.portfolio.click()
    #     self.page.wait_for_load_state("load")
    #     for i in self.sm:
    #         i.click()
    #         self.page.wait_for_load_state("load")

    # def socialmediapage_click(self):
    #     self.portfolio.click()
    #     self.page.wait_for_load_state(state="load")
    #     for social_media_link in self.sm:
    #         with self.page.context.expect_page() as new_page_info:
    #             social_media_link.click()
    #             new_tab = new_page_info.value
    #             new_tab.wait_for_load_state("load",)
    #             new_tab.close()
