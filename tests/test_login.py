"""Fitur: Login (TC01 - TC03). Penanggung jawab: Finda."""
from playwright.sync_api import Page, expect


def do_login(page: Page, base_url: str, email: str, password: str):
    page.goto(f"{base_url}/login")
    page.fill('[data-qa="login-email"]', email)
    page.fill('[data-qa="login-password"]', password)
    page.click('[data-qa="login-button"]')


def test_tc01_login_valid(page: Page, base_url, creds):
    """TC01 (Positif): login dengan email & password valid."""
    do_login(page, base_url, creds["email"], creds["password"])
    expect(page.get_by_text("Logged in as")).to_be_visible()


def test_tc02_login_password_salah(page: Page, base_url, creds):
    """TC02 (Negatif): login dengan password salah -> muncul pesan error."""
    do_login(page, base_url, creds["email"], "password_salah_123")
    expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()
    expect(page.get_by_text("Logged in as")).to_have_count(0)


def test_tc03_login_email_tidak_terdaftar(page: Page, base_url):
    """TC03 (Negatif): login dengan email yang tidak terdaftar."""
    do_login(page, base_url, "email.tidak.ada.99999@example.com", "apaSaja123")
    expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()
