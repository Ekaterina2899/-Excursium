import pytest
from pages.login_page import LoginPage

def test_login_success(browser):
    page = LoginPage(browser)
    page.open()
    # NOTE: replace with a valid test account for real run
    page.login(email='test+autotest@example.com', password='Password123!')
    # after login, URL or element should indicate success
    assert 'account' in browser.current_url or 'profile' in browser.current_url

def test_login_invalid_password(browser):
    page = LoginPage(browser)
    page.open()
    page.login(email='nonexistent@example.com', password='wrongpass')
    err = page.get_error()
    assert err is not None and len(err) > 0
