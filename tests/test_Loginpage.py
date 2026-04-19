import pytest
from page.Loginpage import LoginPage
from util.excelreader import excelreader
er = excelreader(r"C:\Dipankar\VS\Playwright Cogmento 19-04-2026\util\testdata.xlsx", "Sheet1")
@pytest.mark.parametrize("username,password", er)
def test_Loginpage(page, username, password):
    l = LoginPage(page)
    l.login("https://ui.cogmento.com/", username, password)