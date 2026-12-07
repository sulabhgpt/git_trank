class portfolio:
    def __init__(self,page):
        self.page=page

        self.portfolio=page.locator('(//a[text()="Portfolio"])[1]') 

        self.ics_vm=page.locator('//a[@href="https://www.icshomework.in/"]')
        self.wing_vm=page.locator('//a[@href="https://www.wingspharma.com/"]')
        self.arena_vm=page.locator('//a[@href="https://arenasonipat.com/"]')
        self.home360_vm=page.locator('//a[@href="https://home360stores.com/"]')
        self.club_vm=page.locator('(//a[text()="View More"])[5]')
        self.cords_vm=page.locator('(//a[@href="https://cordscable.tranktechnologies.com/"])')

        self.vm=[self.ics_vm,self.wing_vm,self.arena_vm,self.home360_vm,self.cords_vm]



    def portfolio_view_more_option_clicking(self):
        self.portfolio.click()
        for i in self.vm:
                with self.page.context.expect_page() as new_page_info:
                    i.click()
                    new_tab = new_page_info.value
                    new_tab.wait_for_load_state("load")
                    new_tab.close()
    




        