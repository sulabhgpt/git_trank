from config import BASE_URL


class contact_form:
    def __init__(self,page):
        self.page=page

        self.contact=page.locator('(//a[text()="Contact us"])[1]')

        self.name=page.locator('(//input[@name="name"])[2]')
        self.email=page.locator('(//input[@name="email"])[2]')
        self.get_otp=page.locator('(//button[@class="send-otp-btn"])')
        self.otp=page.locator('(//input[@name="otp"])[2]')
        self.company=page.locator('(//input[@name="company"])[2]')
        self.service=page.locator('(//select[@name="service"])[2]')
        self.phone=page.locator('(//input[@name="phone"])[2]')
        self.message=page.locator('(//textarea[@name="message"])[2]')
        self.captcha=page.locator('(//iframe[@title="reCAPTCHA"])[2]')
        self.submit=page.locator('(//input[@type="submit"])[2]')

    def form_fill(self):
        self.contact.click()
        self.name.fill("testuser001")
        self.email.fill("testuser@test.com")
        self.page.once("dialog",lambda dialog:dialog.accept())
        self.get_otp.click()
        self.page.wait_for_timeout(5000)
        self.otp.fill("5678")
        self.page.wait_for_timeout(2000)
        self.company.fill("Test technologies")
        self.service.select_option("Graphic Design")
        self.phone.fill("9900123456")
        self.message.fill("Test address 123\n this is address line2")
        self.page.wait_for_timeout(5000)
        self.page.goto(BASE_URL)