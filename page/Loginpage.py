from playwright.sync_api import expect
class LoginPage():
    def __init__(self, page):
        self.page = page
        self.username = "//*[@name='email']"
        self.password = "//*[@name='password']"
        self.sumbit_button = "//*[@class='ui fluid large blue submit button']"
        self.deals_summary = "//*[text()='Deals Summary']"
    def login(self, url, username, password):
        self.page.goto(url)
        self.page.locator(self.username).fill(username)
        self.page.locator(self.password).fill(password)
        self.page.locator(self.sumbit_button ).click()
        print(self.page.locator((self.deals_summary)).inner_text())
        expect(self.page.locator(self.deals_summary)).to_contain_text("Summary")
        self.page.screenshot(path = r"C:\Dipankar\VS\Playwright Cogmento 19-04-2026\screenshot\login.png")